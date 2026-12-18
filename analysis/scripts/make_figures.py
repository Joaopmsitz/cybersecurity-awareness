#!/usr/bin/env python3
"""Generate five public figures from disclosure-controlled CSVs only."""
from __future__ import annotations

from pathlib import Path
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "analysis" / "public-data"
OUT = ROOT / "results" / "figures"

BLUE = "#1F4E79"
MID = "#5B8DB8"
ORANGE = "#D9822B"
GREY = "#8A94A6"
LIGHT = "#DDE3EA"
TEXT = "#1F2933"
MUTED = "#5F6B7A"

LEGACY_FILES = (
    "fig01_participant_profile.png",
    "fig02_age_groups.png",
    "fig03_communication_channels.png",
    "fig04_phishing_awareness.png",
    "fig05_suspicious_indicators.png",
    "fig06_practical_scenarios.png",
    "fig07_guidance_evaluation.png",
)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "figure.facecolor": "white",
})


def read(name: str) -> pd.DataFrame:
    path = DATA / name
    if not path.exists():
        raise FileNotFoundError(f"Public input not found: {path}")
    return pd.read_csv(path)


def base(title: str, subtitle: str, footnote: str):
    figure = plt.figure(figsize=(10, 5.8), dpi=150)
    figure.text(0.045, 0.965, title, ha="left", va="top",
                fontsize=16, fontweight="bold", color=TEXT)
    figure.text(0.045, 0.91, subtitle, ha="left", va="top",
                fontsize=9, color=MUTED)
    footer = (
        f"{footnote}  N = 82. Voluntary convenience sample; "
        "descriptive only, not generalisable."
    )
    figure.text(0.045, 0.025, footer, ha="left", va="bottom",
                fontsize=7.2, color=MUTED, wrap=True)
    return figure


def horizontal_bars(ax, labels, percentages, counts, colors=None, wrap=32):
    y_positions = np.arange(len(labels))
    bar_colors = colors or [BLUE] * len(labels)

    ax.barh(y_positions, percentages, color=bar_colors, height=0.62, zorder=3)
    ax.set_yticks(y_positions)
    ax.set_yticklabels([textwrap.fill(str(value), wrap) for value in labels])
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xticks(np.arange(0, 101, 20))
    ax.xaxis.set_major_formatter(PercentFormatter(100))
    ax.tick_params(left=False)
    ax.grid(axis="x", color=LIGHT)
    ax.set_axisbelow(True)

    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)

    for index, (percentage, count) in enumerate(zip(percentages, counts)):
        label = f"{int(count)} ({percentage:.1f}%)"
        inside = percentage >= 65
        ax.text(
            percentage - 1.2 if inside else percentage + 1.1,
            index,
            label,
            ha="right" if inside else "left",
            va="center",
            color="white" if inside else TEXT,
            fontsize=8.5,
            fontweight="bold" if inside else "normal",
        )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # Remove filenames from the earlier demographic-heavy figure set.
    for filename in LEGACY_FILES:
        stale_path = OUT / filename
        if stale_path.exists():
            stale_path.unlink()

    channels = read("communication_channels.csv").sort_values("pct")
    figure = base(
        "Channels through which participants receive messages with links",
        "Multiple selections were allowed; percentages may exceed 100% when added.",
        "Only categories meeting the minimum public cell-size rule are shown.",
    )
    axis = figure.add_axes([0.30, 0.19, 0.66, 0.62])
    horizontal_bars(axis, channels.category, channels.pct, channels.n, wrap=33)
    axis.set_xlabel("% of all respondents")
    figure.savefig(OUT / "fig01_communication_channels.png", dpi=300, bbox_inches="tight")
    plt.close(figure)

    phishing = read("phishing_awareness.csv")
    figure = base(
        "Prior awareness of phishing (self-reported)",
        "Share of the 82 respondents selecting each statement; this is familiarity with the term, not demonstrated recognition.",
        "Self-reported awareness is not a direct measure of practical skill.",
    )
    axis = figure.add_axes([0.30, 0.21, 0.66, 0.59])
    horizontal_bars(axis, phishing.category, phishing.pct, phishing.n,
                    [BLUE, MID, GREY], wrap=34)
    axis.set_xlabel("% of respondents")
    figure.savefig(OUT / "fig02_phishing_awareness.png", dpi=300, bbox_inches="tight")
    plt.close(figure)

    indicators = read("suspicious_indicators.csv").sort_values("pct")
    breadth = read("indicator_breadth.csv")
    figure = base(
        "Recognition of suspicious-message indicators",
        "Left: selected warning signs. Right: number of five genuine signs selected per participant.",
        "Low-frequency options are omitted; all published categories meet the minimum cell-size rule.",
    )
    grid = figure.add_gridspec(
        1, 2, left=0.30, right=0.96, top=0.78, bottom=0.21,
        wspace=0.7, width_ratios=[1.55, 1],
    )
    left_axis = figure.add_subplot(grid[0])
    horizontal_bars(left_axis, indicators.category, indicators.pct,
                    indicators.n, wrap=33)
    left_axis.set_title("Each warning sign selected", loc="left")

    right_axis = figure.add_subplot(grid[1])
    horizontal_bars(right_axis, breadth.category, breadth.pct,
                    breadth.n, [MID] * len(breadth), wrap=22)
    right_axis.set_title("Signs selected per participant", loc="left")
    figure.savefig(OUT / "fig03_suspicious_indicators.png", dpi=300, bbox_inches="tight")
    plt.close(figure)

    scenario = read("scenario_aggregate.csv").iloc[0]
    distribution = read("scenario_participant_distribution.csv")
    figure = base(
        "Practical scenarios: aggregate response pattern",
        "Across four hypothetical scenarios, most answer selections matched the project-defined security-conscious option.",
        "The denominator is 328 answer opportunities (82 participants × 4 scenarios), not 328 people.",
    )
    grid = figure.add_gridspec(
        1, 2, left=0.14, right=0.96, top=0.76, bottom=0.22,
        wspace=0.45, width_ratios=[1.3, 1],
    )
    left_axis = figure.add_subplot(grid[0])
    left_axis.barh([0], [scenario.pct_secure], color=BLUE, height=0.45)
    left_axis.barh([0], [scenario.pct_other], left=[scenario.pct_secure],
                   color=ORANGE, height=0.45)
    left_axis.set_xlim(0, 100)
    left_axis.xaxis.set_major_formatter(PercentFormatter(100))
    left_axis.set_yticks([0])
    left_axis.set_yticklabels(["All four scenarios"])
    left_axis.set_xlabel("% of 328 answer opportunities")
    left_axis.text(
        scenario.pct_secure / 2, 0,
        f"{int(scenario.n_secure)} / {int(scenario.response_opportunities)}\n{scenario.pct_secure:.1f}%",
        ha="center", va="center", color="white", fontweight="bold",
    )
    left_axis.text(
        scenario.pct_secure + scenario.pct_other / 2, 0,
        str(int(scenario.n_other)),
        ha="center", va="center", color="white", fontweight="bold",
    )
    left_axis.grid(axis="x", color=LIGHT)
    left_axis.set_axisbelow(True)
    left_axis.set_title("Aggregate answer selections", loc="left")
    for spine in ("top", "right", "left"):
        left_axis.spines[spine].set_visible(False)

    right_axis = figure.add_subplot(grid[1])
    horizontal_bars(right_axis, distribution.category, distribution.pct,
                    distribution.n, [BLUE, MID], wrap=25)
    right_axis.set_title("Participant-level result", loc="left")
    right_axis.set_xlabel("% of participants")
    figure.savefig(OUT / "fig04_practical_scenarios.png", dpi=300, bbox_inches="tight")
    plt.close(figure)

    rating = read("rating_summary_public.csv").set_index("metric")["value"]
    mean = float(str(rating.loc["Mean rating (rounded to one decimal)"]).split()[0])
    median = str(rating.loc["Median rating"])
    figure = base(
        "Evaluation of the educational guidance",
        "One five-star item asked whether the guidance was clear and useful. Detailed frequencies are not published.",
        "Mean and median describe satisfaction; they are not evidence of knowledge gain.",
    )
    figure.text(0.28, 0.56, "MEAN RATING", ha="center",
                fontsize=11, color=MUTED, fontweight="bold")
    figure.text(0.28, 0.39, f"{mean:.1f} / 5", ha="center",
                fontsize=34, color=BLUE, fontweight="bold")
    figure.text(0.72, 0.56, "MEDIAN RATING", ha="center",
                fontsize=11, color=MUTED, fontweight="bold")
    figure.text(0.72, 0.39, median, ha="center",
                fontsize=34, color=BLUE, fontweight="bold")
    figure.text(
        0.5, 0.23,
        "Detailed star-rating counts are withheld under the disclosure rule.",
        ha="center", fontsize=8, color=MUTED,
    )
    figure.savefig(OUT / "fig05_guidance_evaluation.png", dpi=300, bbox_inches="tight")
    plt.close(figure)

    print(f"Generated 5 public-safe figures in {OUT}")


if __name__ == "__main__":
    main()
