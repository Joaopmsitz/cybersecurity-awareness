import unittest

import pandas as pd

import config as C
import helpers as H
from analyze import occupation_category, single_choice_rows


class AnalysisEngineTests(unittest.TestCase):
    def test_normalize_accents_and_punctuation(self):
        self.assertEqual(H.normalize("  E-mail / AÇÃO  "), "e mail acao")

    def test_find_columns_maps_google_forms_headers(self):
        headers = [
            "Carimbo de data/hora",
            "Você concorda em participar voluntariamente desta atividade de extensão?",
            "Idade em anos completos (opcional)",
        ]
        mapping = H.find_columns(headers, {
            "timestamp": C.COLUMN_ALIASES["timestamp"],
            "consent": C.COLUMN_ALIASES["consent"],
            "age": C.COLUMN_ALIASES["age"],
        })
        self.assertEqual(mapping["age"], headers[2])

    def test_multiselect_matches_options(self):
        selected = H.parse_multiselect(
            "WhatsApp, E-mail, Instagram, Facebook ou outras redes sociais",
            C.CHANNEL_OPTIONS,
        )
        self.assertEqual(len(selected), 3)

    def test_small_categories_are_merged(self):
        result = H.merge_small_categories({"A": 20, "B": 3, "C": 2}, 5, "Other")
        self.assertEqual(result, {"A": 20, "Other": 5})

    def test_single_choice_counts(self):
        rows = single_choice_rows(
            pd.Series(["Sim, sei o que significa.", "Não, nunca tinha ouvido falar."]),
            C.PHISHING_OPTIONS,
            "phishing",
        )
        self.assertEqual(sum(row["n"] for row in rows), 2)

    def test_occupation_rule_is_coarse(self):
        self.assertEqual(occupation_category("Estudante universitário"), "Student")


if __name__ == "__main__":
    unittest.main()
