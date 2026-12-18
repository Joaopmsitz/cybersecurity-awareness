#!/usr/bin/env python3
"""Create the intentionally limited, disclosure-controlled public data release.

Input: detailed local outputs from analysis/scripts/analyze.py.
Output: selected aggregate tables in analysis/public-data/.

Demographic breakdowns, response-completeness tables and small-cell diagnostics
are intentionally withheld from the public release. Never commit
analysis/aggregated-data/ or data/private/.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

MIN_CELL = 5
ROOT = Path(__file__).resolve().parents[2]
SRC_DEFAULT = ROOT / "analysis" / "aggregated-data"
OUT_DEFAULT = ROOT / "analysis" / "public-data"

WITHHELD_FILES = (
    "participant_completeness.csv",
    "occupation_categories.csv",
    "age_groups.csv",
    "age_summary_public.csv",
    "internet_use_summary.csv",
    "indicator_summary_public.csv",
)


def load(src: Path, name: str) -> pd.DataFrame:
    path = src / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Required analysis table not found: {path.name}")
    return pd.read_csv(path)


def check_safe(df: pd.DataFrame, label: str) -> None:
    if "n" in df.columns:
        counts = pd.to_numeric(df["n"], errors="coerce").fillna(0).astype(int)
        if counts.between(1, MIN_CELL - 1).any():
            raise ValueError(f"{label}: a public cell below {MIN_CELL} remains.")


def save(df: pd.DataFrame, out: Path, name: str) -> None:
    check_safe(df, name)
    df.to_csv(out / f"{name}.csv", index=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=SRC_DEFAULT)
    parser.add_argument("--output", type=Path, default=OUT_DEFAULT)
    args = parser.parse_args()

    source = args.source
    output = args.output
    output.mkdir(parents=True, exist_ok=True)

    # Remove outputs from earlier releases that are no longer approved for publication.
    for filename in WITHHELD_FILES:
        stale_path = output / filename
        if stale_path.exists():
            stale_path.unlink()

    # Publish only selected, disclosure-controlled awareness measures.
    for name in ("communication_channels", "phishing_awareness",
                 "suspicious_indicators", "indicator_breadth"):
        df = load(source, name)

        if name in ("communication_channels", "suspicious_indicators"):
            df = df[pd.to_numeric(df["n"], errors="coerce").fillna(0).astype(int).ge(MIN_CELL)].copy()

        save(df, output, name)

    # Publish an aggregate across all four scenarios, not scenario-level counts.
    scenarios = load(source, "scenario_results")
    secure = int(pd.to_numeric(scenarios["n_secure"]).sum())
    opportunities = int(pd.to_numeric(scenarios["valid_n"]).sum())
    other = opportunities - secure

    if min(secure, other) < MIN_CELL:
        raise ValueError("Aggregate scenario totals do not meet the disclosure threshold.")

    pd.DataFrame([{
        "metric": "Security-conscious selections across all four scenarios",
        "n_secure": secure,
        "n_other": other,
        "response_opportunities": opportunities,
        "pct_secure": round(100 * secure / opportunities, 1),
        "pct_other": round(100 * other / opportunities, 1),
    }]).to_csv(output / "scenario_aggregate.csv", index=False)

    distribution = load(source, "scenario_secure_count")
    save(distribution, output, "scenario_participant_distribution")

    # Publish summary measures only; do not export the rating distribution.
    rating = load(source, "rating_summary")
    mean = float(rating.loc[rating.metric == "mean_rating", "value"].iloc[0])
    median = float(rating.loc[rating.metric == "median_rating", "value"].iloc[0])
    pd.DataFrame([
        {"metric": "Mean rating (rounded to one decimal)", "value": f"{mean:.1f} / 5"},
        {"metric": "Median rating", "value": f"{median:g}"},
    ]).to_csv(output / "rating_summary_public.csv", index=False)

    metadata_path = source / "analysis_metadata.json"
    source_metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.exists() else {}
    public_metadata = {
        key: source_metadata[key]
        for key in ("N_analysed", "n_excluded_by_row", "n_excluded_no_consent", "min_cell_size")
        if key in source_metadata
    }
    public_metadata.update({
        "minimum_public_cell_size": MIN_CELL,
        "private_source_hash_published": False,
        "individual_records_published": False,
        "demographic_breakdowns_published": False,
        "response_completeness_table_published": False,
        "scenario_level_counts_published": False,
        "rating_distribution_published": False,
    })
    (output / "public_metadata.json").write_text(
        json.dumps(public_metadata, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote disclosure-controlled public tables to {output}")


if __name__ == "__main__":
    main()
