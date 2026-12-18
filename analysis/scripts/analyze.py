#!/usr/bin/env python3
"""Analyze the PRIVATE Google Forms Excel export and write private aggregates.

Run from the repository root:
    python analysis/scripts/analyze.py

The workbook is read-only. No names, timestamps, raw free-text, exact ages,
row-level records, or source-file fingerprint are written to the output.
"""
from __future__ import annotations

import argparse
import json
import platform
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import helpers as H

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = ROOT / "data" / "private" / "responses.xlsx"
DEFAULT_OUTPUT = ROOT / "analysis" / "aggregated-data"
DEFAULT_OCCUPATION_MAP = ROOT / "data" / "private" / "occupation_map.csv"
TABLE_COLUMNS = ["question_id", "category", "n", "pct", "denominator_n",
                 "denominator_basis", "count_below_min_cell"]


def write_table(rows: list[dict], path: Path) -> None:
    pd.DataFrame(rows, columns=TABLE_COLUMNS).to_csv(path, index=False, encoding="utf-8-sig")


def write_df(df: pd.DataFrame, path: Path) -> None:
    df.to_csv(path, index=False, encoding="utf-8-sig")


def table_row(qid: str, category: str, n: int, denominator: int, basis: str) -> dict:
    return {
        "question_id": qid, "category": category, "n": int(n),
        "pct": H.pct(n, denominator), "denominator_n": int(denominator),
        "denominator_basis": basis,
        "count_below_min_cell": bool(0 < int(n) < C.MIN_CELL_SIZE),
    }


def load_data(path: Path) -> tuple[pd.DataFrame, dict]:
    if not path.exists():
        raise FileNotFoundError(f"Workbook not found: {path}")
    raw = pd.read_excel(path, sheet_name=0, engine="openpyxl")
    mapping = H.find_columns(raw.columns, C.COLUMN_ALIASES)
    df = raw[list(mapping.values())].copy()
    df.columns = list(mapping.keys())
    df.insert(0, "_source_row", np.arange(2, len(df) + 2))

    consent = df["consent"].astype(str).str.strip().str.lower().str.startswith("sim")
    info = {
        "n_loaded": int(len(df)),
        "n_excluded_no_consent": int((~consent).sum()),
        "n_excluded_by_row": 0,
        "N_analysed": int(consent.sum()),
    }
    df = df.loc[consent].copy().reset_index(drop=True)
    if df.empty:
        raise ValueError("No consented responses were found. Check the consent column mapping.")
    return df, info


def single_choice_rows(series: pd.Series, labels: dict, qid: str) -> list[dict]:
    valid = H.answered(series)
    normalized_labels = {H.normalize(k): v for k, v in labels.items()}
    counts = {label: 0 for label in labels.values()}
    unknown = []
    for value in valid:
        key = H.normalize(value)
        if key in normalized_labels:
            counts[normalized_labels[key]] += 1
        else:
            unknown.append(value)
    if unknown:
        raise ValueError(f"Unknown answer(s) in {qid}: {sorted(set(unknown))[:5]}. Update config.py.")
    return [table_row(qid, label, n, len(valid), "respondents who answered this question")
            for label, n in counts.items()]


def multiselect_rows(series: pd.Series, options: dict, qid: str):
    valid = H.answered(series)
    parsed = [H.parse_multiselect(value, options) for value in valid]
    rows = []
    for raw_label, public_label in options.items():
        count = sum(raw_label in selected for selected in parsed)
        rows.append(table_row(qid, public_label, count, len(valid),
                              "respondents who answered; multiple selections allowed"))
    unmatched = [str(v) for v, selected in zip(valid.tolist(), parsed) if not selected]
    if unmatched:
        # A single question may have options selected with an unexpected delimiter or label.
        raise ValueError(f"Could not parse {len(unmatched)} {qid} response(s). "
                         "Check the raw option wording in config.py before trusting results.")
    return parsed, rows


def occupation_category(value: object, private_map: dict[str, str] | None = None) -> str:
    text = H.normalize(value)
    if not text:
        return ""
    if private_map is not None and text in private_map:
        return private_map[text]
    for pattern, category in C.OCCUPATION_RULES:
        if re.search(pattern, text, flags=re.IGNORECASE):
            return category
    return C.OCCUPATION_NATURAL_OTHER


def load_occupation_map(path: Path) -> dict[str, str] | None:
    if not path.exists():
        return None
    mapping_df = pd.read_csv(path, dtype=str).fillna("")
    required = {"normalised_text", "category"}
    if not required.issubset(mapping_df.columns):
        raise ValueError("occupation_map.csv must have columns: normalised_text,category")
    return {H.normalize(r.normalised_text): r.category.strip()
            for r in mapping_df.itertuples(index=False) if r.normalised_text.strip() and r.category.strip()}


def run(input_path: Path = DEFAULT_INPUT, output_dir: Path = DEFAULT_OUTPUT,
        occupation_map_path: Path = DEFAULT_OCCUPATION_MAP) -> None:
    df, info = load_data(input_path)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    N = len(df)

    meta = {
        **info,
        "min_cell_size": C.MIN_CELL_SIZE,
        "positive_rating_threshold": C.POSITIVE_RATING_THRESHOLD,
        "analysis_note": "Private aggregate outputs. Do not publish this directory directly.",
        "python": platform.python_version(),
        "pandas": pd.__version__,
    }

    # Completeness: retain only question IDs required by the participant-profile figure
    # plus the other survey questions for transparent missingness review.
    completeness = []
    for qid, description in C.QUESTION_CATALOG:
        valid_n = int((~df[qid].map(H.is_blank)).sum())
        completeness.append({"question_id": qid, "question": description,
                             "valid_n": valid_n, "missing_n": N - valid_n,
                             "pct_valid": H.pct(valid_n, N), "total_respondents": N})
    write_df(pd.DataFrame(completeness), out / "participation_completeness.csv")

    # Age: report only coarse bands in the aggregate output, never exact ages.
    ages_all = pd.to_numeric(df["age"], errors="coerce")
    plausible = ages_all.between(*C.PLAUSIBLE_AGE_RANGE)
    ages = ages_all[plausible].astype(int)
    meta["n_age_implausible_treated_as_missing"] = int((ages_all.notna() & ~plausible).sum())
    bands = H.merge_small_ordered(H.count_into_bands(ages), C.MIN_CELL_SIZE)
    age_rows = []
    for item in bands:
        category = H.band_label_age(item)
        age_rows.append(table_row("age_group", category, item["n"], len(ages),
                                  "respondents who reported a plausible age"))
    write_table(age_rows, out / "age_groups.csv")
    age_metrics = [
        {"metric": "n_reported", "value": len(ages)},
        {"metric": "n_not_reported", "value": N - len(ages)},
        {"metric": "median_age", "value": round(float(ages.median()), 1) if len(ages) else None},
        {"metric": "q1_age", "value": round(float(ages.quantile(.25)), 1) if len(ages) else None},
        {"metric": "q3_age", "value": round(float(ages.quantile(.75)), 1) if len(ages) else None},
        {"metric": "mean_age", "value": round(float(ages.mean()), 1) if len(ages) else None},
    ]
    write_df(pd.DataFrame(age_metrics), out / "age_summary.csv")

    # Occupation coding: automatic rule set unless a PRIVATE, manually reviewed map exists.
    occ_map = load_occupation_map(occupation_map_path)
    occ_raw = H.answered(df["occupation"])
    coded = occ_raw.map(lambda x: occupation_category(x, occ_map))
    occ_counts = H.merge_small_categories(coded.value_counts().to_dict(), C.MIN_CELL_SIZE,
                                          C.OCCUPATION_OTHER_LABEL)
    ordered_occ = sorted(occ_counts.items(), key=lambda kv: (kv[0] == C.OCCUPATION_OTHER_LABEL, -kv[1], kv[0]))
    occ_rows = [table_row("occupation_group", k, v, len(coded),
                          "respondents who reported an occupation") for k, v in ordered_occ]
    write_table(occ_rows, out / "occupation_categories.csv")
    meta["occupation_coding"] = ("private mapping file" if occ_map is not None else
                                  "generic keyword rules; manually review before interpreting")

    # Internet-use frequency and communication channels.
    write_table(single_choice_rows(df["frequency"], C.FREQUENCY_OPTIONS, "internet_frequency"),
                out / "internet_frequency.csv")
    _, channel_rows = multiselect_rows(df["channels"], C.CHANNEL_OPTIONS, "channels")
    write_table(channel_rows, out / "communication_channels.csv")

    # Prior awareness of phishing and suspicious-message indicators.
    write_table(single_choice_rows(df["phishing"], C.PHISHING_OPTIONS, "phishing_awareness"),
                out / "phishing_awareness.csv")
    parsed_indicators, indicator_rows = multiselect_rows(df["indicators"], C.INDICATOR_OPTIONS, "indicators")
    write_table(indicator_rows, out / "suspicious_indicators.csv")

    flag_set = C.INDICATOR_RED_FLAGS
    cannot_id = next(iter(C.INDICATOR_CANNOT_IDENTIFY))
    breadth = [len(flag_set.intersection(answer)) for answer in parsed_indicators]
    said_cannot = [cannot_id in answer for answer in parsed_indicators]
    contradictory = [n > 0 and said for n, said in zip(breadth, said_cannot)]
    breadth_counts = [{"lo": k, "hi": k, "n": breadth.count(k)} for k in range(6)]
    breadth_groups = H.merge_small_ordered(breadth_counts, C.MIN_CELL_SIZE)
    breadth_rows = [table_row("indicator_breadth",
                              H.label_count_group(g["lo"], g["hi"], 5, "warning signs"),
                              g["n"], len(breadth),
                              "respondents who answered; counts only the five genuine warning signs")
                    for g in breadth_groups]
    write_table(breadth_rows, out / "indicator_breadth.csv")
    all_five = sum(n == 5 for n in breadth)
    non_contradictory_all_five = sum(n == 5 and not c for n, c in zip(breadth, contradictory))
    indicator_summary = [
        {"metric": "selected_all_five_warning_signs", "value": all_five,
         "denominator_n": len(breadth), "pct": H.pct(all_five, len(breadth))},
        {"metric": "selected_all_five_excluding_contradictory", "value": non_contradictory_all_five,
         "denominator_n": len(breadth), "pct": H.pct(non_contradictory_all_five, len(breadth))},
        {"metric": "contradictory_responses", "value": sum(contradictory),
         "denominator_n": len(breadth), "pct": H.pct(sum(contradictory), len(breadth))},
    ]
    write_df(pd.DataFrame(indicator_summary), out / "indicator_summary.csv")

    # Practical scenarios. The answer key is explicit and checked against the option text.
    scenario_rows = []
    scenario_flags: dict[str, pd.Series] = {}
    for key, spec in C.SCENARIOS.items():
        series = H.answered(df[key])
        letters = series.str.extract(r"^([A-D])\.", expand=False)
        if letters.isna().any():
            raise ValueError(f"{key}: one or more answers do not start with A., B., C. or D.")
        secure = letters == spec["secure_letter"]
        selected_secure = series[secure]
        if not selected_secure.map(lambda x: H.normalize(x).startswith(H.normalize(spec["secure_prefix"]))).all():
            raise ValueError(f"{key}: configured answer key does not match the expected safe option text.")
        scenario_flags[key] = secure
        n_secure, denominator = int(secure.sum()), len(series)
        scenario_rows.append({
            "scenario_id": key, "scenario": spec["label"],
            "secure_option_letter": spec["secure_letter"],
            "n_secure": n_secure, "n_other": denominator - n_secure,
            "pct_secure": H.pct(n_secure, denominator), "valid_n": denominator,
            "denominator_basis": "respondents who answered this scenario",
        })
    write_df(pd.DataFrame(scenario_rows), out / "scenario_results.csv")
    scenario_complete = pd.concat(scenario_flags, axis=1).dropna()
    safe_count = scenario_complete.sum(axis=1).astype(int).tolist()
    n_scenarios = len(C.SCENARIOS)
    secure_dist = [{"lo": k, "hi": k, "n": safe_count.count(k)} for k in range(n_scenarios + 1)]
    secure_groups = H.merge_small_ordered(secure_dist, C.MIN_CELL_SIZE)
    secure_rows = [table_row("secure_answers_count",
                             H.label_count_group(g["lo"], g["hi"], n_scenarios, "secure answers"),
                             g["n"], len(safe_count),
                             "respondents who answered all four scenarios")
                   for g in secure_groups]
    write_table(secure_rows, out / "scenario_secure_count.csv")
    meta["answer_key"] = {k: v["secure_letter"] for k, v in C.SCENARIOS.items()}

    # Rating; only numerical 1-5 values are accepted.
    rating_text = df["rating"].astype(str).str.extract(r"([1-5])", expand=False)
    rating = pd.to_numeric(rating_text, errors="coerce").dropna().astype(int)
    invalid_rating_n = int((~df["rating"].map(H.is_blank)).sum() - len(rating))
    if invalid_rating_n:
        raise ValueError(f"Found {invalid_rating_n} non-empty evaluation value(s) that are not 1-5 stars.")
    rating_rows = [table_row("rating", f"{k} star" + ("s" if k != 1 else ""),
                             int((rating == k).sum()), len(rating),
                             "respondents who answered this question") for k in range(1, 6)]
    write_table(rating_rows, out / "rating_distribution.csv")
    positive = int((rating >= C.POSITIVE_RATING_THRESHOLD).sum())
    five = int((rating == 5).sum())
    rating_summary = [
        {"metric": "mean_rating", "value": round(float(rating.mean()), 2) if len(rating) else None,
         "denominator_n": len(rating), "definition": "arithmetic mean of 1-5 star ratings"},
        {"metric": "median_rating", "value": float(rating.median()) if len(rating) else None,
         "denominator_n": len(rating), "definition": "median of 1-5 star ratings"},
        {"metric": "positive_n", "value": positive, "denominator_n": len(rating),
         "definition": "ratings of 4 or 5 stars"},
        {"metric": "positive_pct", "value": H.pct(positive, len(rating)), "denominator_n": len(rating),
         "definition": "% of respondents rating 4-5 stars"},
        {"metric": "five_star_n", "value": five, "denominator_n": len(rating),
         "definition": "ratings of exactly 5 stars"},
        {"metric": "five_star_pct", "value": H.pct(five, len(rating)), "denominator_n": len(rating),
         "definition": "% of respondents rating 5 stars"},
    ]
    write_df(pd.DataFrame(rating_summary), out / "rating_summary.csv")

    (out / "analysis_metadata.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Analysis complete: N={N}; loaded={info['n_loaded']}; "
          f"no-consent excluded={info['n_excluded_no_consent']}")
    print(f"Private aggregate outputs: {out}")
    print("Do not upload this directory to GitHub. Run the disclosure sanitizer before public release.")


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--occupation-map", type=Path, default=DEFAULT_OCCUPATION_MAP)
    args = parser.parse_args(argv)
    run(args.input, args.output_dir, args.occupation_map)


if __name__ == "__main__":
    main(sys.argv[1:])
