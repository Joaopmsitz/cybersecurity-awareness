"""Reusable, privacy-conscious helpers for the survey analysis."""
from __future__ import annotations

import re
import unicodedata
from collections import Counter
from typing import Iterable

import pandas as pd


def normalize(value: object) -> str:
    if value is None or pd.isna(value):
        return ""
    text = unicodedata.normalize("NFKD", str(value))
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^a-z0-9 ]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def is_blank(value: object) -> bool:
    if value is None:
        return True
    try:
        if pd.isna(value):
            return True
    except (TypeError, ValueError):
        pass
    return str(value).strip() == ""


def pct(n: int | float, denominator: int | float) -> float:
    return round((float(n) / float(denominator) * 100.0), 1) if denominator else 0.0


def find_columns(columns: Iterable[object], aliases: dict[str, list[str]]) -> dict[str, object]:
    """Map canonical question IDs to source headers; fail loudly if ambiguous/missing."""
    source = list(columns)
    normalized = {col: normalize(col) for col in source}
    found: dict[str, object] = {}
    missing: list[str] = []
    for key, candidates in aliases.items():
        needles = [normalize(x) for x in candidates]
        matches = [col for col, header in normalized.items()
                   if any(needle and needle in header for needle in needles)]
        # Prefer the longest matching question text if multiple columns match.
        if len(matches) == 1:
            found[key] = matches[0]
        elif len(matches) > 1:
            ranked = sorted(matches, key=lambda col: max(
                (len(n) for n in needles if n in normalized[col]), default=0), reverse=True)
            best_len = max((len(n) for n in needles if n in normalized[ranked[0]]), default=0)
            best = [col for col in ranked if max((len(n) for n in needles if n in normalized[col]), default=0) == best_len]
            if len(best) == 1:
                found[key] = best[0]
            else:
                raise ValueError(f"Ambiguous source columns for '{key}': {best}")
        else:
            missing.append(key)
    if missing:
        raise ValueError("Missing expected survey column(s): " + ", ".join(missing) +
                         ". Run the header diagnostic and update config.py aliases if needed.")
    return found


def answered(series: pd.Series) -> pd.Series:
    mask = ~series.map(is_blank)
    return series[mask].astype(str).str.strip()


def parse_multiselect(raw: object, options: dict[str, str]) -> set[str]:
    """Match full Google Forms option labels inside a multi-select export cell."""
    value = normalize(raw)
    selected = set()
    for option in options:
        needle = normalize(option)
        if needle and needle in value:
            selected.add(option)
    return selected


def merge_small_categories(counts: dict[str, int], min_size: int,
                           other_label: str = "Other") -> dict[str, int]:
    visible = {k: int(v) for k, v in counts.items() if int(v) >= min_size}
    small_total = sum(int(v) for v in counts.values() if 0 < int(v) < min_size)
    if small_total:
        visible[other_label] = visible.get(other_label, 0) + small_total
    return visible


def merge_small_ordered(counts: list[dict], min_size: int) -> list[dict]:
    """Merge adjacent ordered intervals until each output interval has >= min_size."""
    if not counts:
        return []
    result: list[dict] = []
    current = None
    for item in counts:
        if current is None:
            current = {"lo": item["lo"], "hi": item["hi"], "n": int(item["n"])}
        else:
            current["hi"] = item["hi"]
            current["n"] += int(item["n"])
        if current["n"] >= min_size:
            result.append(current)
            current = None
    if current is not None:
        if result:
            result[-1]["hi"] = current["hi"]
            result[-1]["n"] += current["n"]
        else:
            result.append(current)
    return result


def label_count_group(lo: int, hi: int, maximum: int, noun: str) -> str:
    if lo == hi:
        return f"{lo} {noun}"
    if hi == maximum:
        return f"{lo}+ {noun}"
    return f"{lo}-{hi} {noun}"


def band_label_age(item: dict) -> str:
    lo, hi = int(item["lo"]), int(item["hi"])
    if lo == 10 and hi == 17:
        return "Under 18"
    if lo == 18 and hi == 24:
        return "18-24"
    if lo == 25 and hi == 34:
        return "25-34"
    if lo == 35 and hi == 44:
        return "35-44"
    if lo >= 45:
        return "45+"
    return f"{lo}-{hi}"


def count_into_bands(values: pd.Series) -> list[dict]:
    bins = [(10, 17), (18, 24), (25, 34), (35, 44), (45, 100)]
    out = []
    for lo, hi in bins:
        out.append({"lo": lo, "hi": hi, "n": int(values.between(lo, hi).sum())})
    return out
