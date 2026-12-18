from pathlib import Path
import unittest

import pandas as pd

from sanitize_public_outputs import check_safe

ROOT = Path(__file__).resolve().parents[2]
PUBLIC_DATA = ROOT / "analysis" / "public-data"
FIGURES = ROOT / "results" / "figures"
MIN_CELL = 5


class TestPublicDisclosure(unittest.TestCase):
    def test_public_count_tables_have_no_small_cells(self):
        for path in PUBLIC_DATA.glob("*.csv"):
            frame = pd.read_csv(path)
            for column in ("n",):
                if column in frame.columns:
                    counts = pd.to_numeric(frame[column], errors="coerce").fillna(0)
                    self.assertFalse(
                        counts.between(1, MIN_CELL - 1).any(),
                        msg=f"{path.name} contains a count below {MIN_CELL}",
                    )

        scenario = pd.read_csv(PUBLIC_DATA / "scenario_aggregate.csv")
        self.assertGreaterEqual(int(scenario.loc[0, "n_secure"]), MIN_CELL)
        self.assertGreaterEqual(int(scenario.loc[0, "n_other"]), MIN_CELL)

    def test_scenario_aggregate_matches_published_data(self):
        frame = pd.read_csv(PUBLIC_DATA / "scenario_aggregate.csv")
        row = frame.iloc[0]
        self.assertEqual(int(row["n_secure"]), 313)
        self.assertEqual(int(row["n_other"]), 15)
        self.assertEqual(int(row["response_opportunities"]), 328)
        self.assertEqual(round(float(row["pct_secure"]), 1), 95.4)

    def test_participant_distribution_is_complete_and_threshold_safe(self):
        frame = pd.read_csv(PUBLIC_DATA / "scenario_participant_distribution.csv")
        self.assertEqual(int(frame["n"].sum()), 82)
        self.assertTrue((frame["n"] >= MIN_CELL).all())
        self.assertEqual(int(frame.loc[frame["category"] == "4 secure answers", "n"].iloc[0]), 76)

    def test_demographic_and_completeness_outputs_are_withheld(self):
        withheld = (
            "participant_completeness.csv",
            "occupation_categories.csv",
            "age_groups.csv",
            "age_summary_public.csv",
            "internet_use_summary.csv",
            "indicator_summary_public.csv",
        )
        for filename in withheld:
            self.assertFalse((PUBLIC_DATA / filename).exists(), msg=f"{filename} should be withheld")

    def test_exactly_five_public_figures_are_present(self):
        expected = {
            "fig01_communication_channels.png",
            "fig02_phishing_awareness.png",
            "fig03_suspicious_indicators.png",
            "fig04_practical_scenarios.png",
            "fig05_guidance_evaluation.png",
        }
        actual = {path.name for path in FIGURES.glob("*.png")}
        self.assertEqual(actual, expected)

    def test_sanitizer_rejects_small_cells(self):
        unsafe = pd.DataFrame([{"category": "small group", "n": 3}])
        with self.assertRaises(ValueError):
            check_safe(unsafe, "synthetic test")


if __name__ == "__main__":
    unittest.main()
