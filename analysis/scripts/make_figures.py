#!/usr/bin/env python3
"""Generate five publication-safe figures from public aggregate CSVs only."""
from __future__ import annotations

from pathlib import Path
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import MultipleLocator, PercentFormatter

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "analysis" / "public-data"
OUT = ROOT / "results" / "figures"

# Shared visual identity inspired by the alternate review package.
NAVY = "#17324D"
BLUE = "#287DA8"
TEAL = "#2A9D8F"
AMBER = "#E9C46A"
CORAL = "#E76F51"
TEXT = "#243746"
MUTED = "#718096"
GRID = "#E8EDF2"

FIGURES = (
    "fig01_communication_channels.png",
    "fig02_phishing_awareness.png",
    "fig03_suspicious_indicators.png",
    "fig04_practical_scenarios.png",
    "fig05_guidance_evaluation.png",
)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": TEXT,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})


def read(name: str) -> pd.DataFrame:
    path = DATA / name
    if not path.exists():
        raise FileNotFoundError(f"Public input not found: {path}")
    return pd.read_csv(path)


def canvas(title: str, subtitle: str, note: str, *, size=(10.8, 6.3)):
    fig = plt.figure(figsize=size, dpi=160)
    fig.text(0.055, 0.955, title, ha="left", va="top",
             fontsize=17, fontweight="bold", color=NAVY)
    fig.text(0.057, 0.900, subtitle, ha="left", va="top",
             fontsize=9.2, color=MUTED)
    fig.text(0.057, 0.035, note, ha="left", va="bottom",
             fontsize=7.4, color=MUTED, wrap=True)
    return fig


def style_axis(ax, *, xmax=100, xlabel="% of respondents", tick_step=20):
    ax.set_xlim(0, xmax)
    ax.xaxis.set_major_locator(MultipleLocator(tick_step))
    ax.xaxis.set_major_formatter(PercentFormatter(100))
    ax.set_xlabel(xlabel, fontsize=8.5, labelpad=9)
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, pad=9, labelsize=8.2)
    ax.tick_params(axis="x", length=0, labelsize=8)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)


def horizontal_bars(ax, frame: pd.DataFrame, *, color=BLUE, colors=None,
                    label_column="category", percent_column="pct",
                    count_column="n", wrap=34, max_x=110,
                    xlabel="Share of respondents", bar_height=0.58,
                    annotation_size=8.1):
    frame = frame.sort_values(percent_column, ascending=False).reset_index(drop=True)
    labels = [textwrap.fill(str(v), width=wrap) for v in frame[label_column]]
    values = frame[percent_column].astype(float).to_numpy()
    counts = frame[count_column].astype(int).to_numpy()
    positions = np.arange(len(frame))
    bar_colors = colors if colors is not None else [color] * len(frame)
    ax.barh(positions, values, height=bar_height, color=bar_colors,
            edgecolor="none", zorder=3)
    ax.set_yticks(positions)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    style_axis(ax, xmax=max_x, xlabel=xlabel)

    for y, (value, count) in enumerate(zip(values, counts)):
        label = f"{count}  ({value:.1f}%)"
        ax.text(value + 1.3, y, label, ha="left", va="center",
                fontsize=annotation_size, color=TEXT, fontweight="bold")
    return frame


def save(fig, filename: str) -> None:
    fig.savefig(OUT / filename, dpi=300, bbox_inches="tight", pad_inches=0.22)
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # Remove figure filenames from older releases; publish exactly the five current figures.
    for path in OUT.glob("*.png"):
        if path.name not in FIGURES:
            path.unlink()

    # 01 — communication channels
    channels = read("communication_channels.csv")
    fig = canvas(
        "Where participants receive messages with links",
        "Multiple selections were allowed · Valid respondents: 82",
        "Percentages use all respondents who answered. Because multiple selections were allowed, totals may exceed 100%. Categories below n=5 are not displayed.",
    )
    ax = fig.add_axes([0.34, 0.17, 0.59, 0.66])
    horizontal_bars(ax, channels, color=TEAL, wrap=34, max_x=110,
                    xlabel="Share of respondents")
    save(fig, FIGURES[0])

    # 02 — self-reported phishing awareness
    phishing = read("phishing_awareness.csv")
    order = [
        "No, had never heard of it",
        "Yes, I know what it means",
        "Heard of it, but cannot explain it",
    ]
    phishing["_order"] = phishing["category"].map({v: i for i, v in enumerate(order)})
    fig = canvas(
        "Self-reported awareness of phishing",
        "How participants described their familiarity with the term · Valid respondents: 82",
        "This measures familiarity with the term, not demonstrated ability to recognise a phishing attempt. Categories below n=5 are not displayed.",
    )
    ax = fig.add_axes([0.39, 0.19, 0.54, 0.63])
    frame = phishing.sort_values("_order", ascending=True).reset_index(drop=True)
    labels = [textwrap.fill(str(v), 38) for v in frame["category"]]
    vals = frame["pct"].astype(float).to_numpy()
    ns = frame["n"].astype(int).to_numpy()
    colors = [BLUE, TEAL, AMBER]
    y = np.arange(len(frame))
    ax.barh(y, vals, color=colors, height=0.62, edgecolor="none", zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    style_axis(ax, xmax=110, xlabel="Share of respondents")
    for yi, (v, n) in enumerate(zip(vals, ns)):
        ax.text(v + 1.3, yi, f"{n}  ({v:.1f}%)", va="center", ha="left",
                fontsize=8.2, color=TEXT, fontweight="bold")
    save(fig, FIGURES[1])

    # 03 — suspicious indicators and breadth of recognition
    indicators = read("suspicious_indicators.csv")
    breadth = read("indicator_breadth.csv")
    fig = canvas(
        "Recognition of suspicious-message indicators",
        "Selected warning signs and the number of genuine warning signs identified per participant · N=82",
        "The first panel allows multiple selections. The second groups participants by how many of the five genuine warning signs they selected. Categories below n=5 are not displayed.",
        size=(12.2, 6.9),
    )
    left = fig.add_axes([0.29, 0.18, 0.39, 0.64])
    horizontal_bars(left, indicators, color=BLUE, wrap=34, max_x=115,
                    xlabel="Share of respondents", annotation_size=7.6, bar_height=0.56)
    left.set_title("Warning signs selected", loc="left", fontsize=10,
                   color=NAVY, fontweight="bold", pad=13)

    right = fig.add_axes([0.77, 0.22, 0.18, 0.60])
    horizontal_bars(right, breadth, color=TEAL, wrap=23, max_x=115,
                    xlabel="Share of respondents", annotation_size=7.2, bar_height=0.56)
    right.set_title("Signs identified per person", loc="left", fontsize=10,
                    color=NAVY, fontweight="bold", pad=13)
    save(fig, FIGURES[2])

    # 04 — safe aggregate scenario outcome + participant distribution
    scenario = read("scenario_aggregate.csv").iloc[0]
    distribution = read("scenario_participant_distribution.csv")
    fig = canvas(
        "Responses to four practical scam scenarios",
        "Security-conscious choices across hypothetical situations · 82 participants × 4 scenarios",
        "The left panel counts 328 answer opportunities, not 328 people. The right panel groups participants by their total number of security-conscious choices. Scenario-by-scenario counts are withheld under the disclosure rule.",
        size=(11.6, 6.5),
    )
    left = fig.add_axes([0.13, 0.31, 0.44, 0.33])
    secure = float(scenario["pct_secure"])
    other = float(scenario["pct_other"])
    left.barh([0], [secure], color=TEAL, height=0.48, edgecolor="none", zorder=3)
    left.barh([0], [other], left=[secure], color=CORAL, height=0.48,
              edgecolor="none", zorder=3)
    left.set_xlim(0, 110)
    left.xaxis.set_major_locator(MultipleLocator(20))
    left.xaxis.set_major_formatter(PercentFormatter(100))
    left.set_yticks([0])
    left.set_yticklabels(["All four scenarios"])
    left.set_xlabel("Share of answer opportunities", fontsize=8.5, labelpad=9)
    left.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    left.set_axisbelow(True)
    left.tick_params(axis="both", length=0, labelsize=8)
    for side in ("top", "right", "left", "bottom"):
        left.spines[side].set_visible(False)
    left.text(secure / 2, 0,
              f"{int(scenario['n_secure'])}/{int(scenario['response_opportunities'])}\n{secure:.1f}%",
              ha="center", va="center", color="white", fontsize=9,
              fontweight="bold")
    left.text(secure + other + 1.5, 0,
              f"{int(scenario['n_other'])}  ({other:.1f}%)",
              ha="left", va="center", color=TEXT, fontsize=8, fontweight="bold")
    left.set_title("All answer selections", loc="left", fontsize=10,
                   color=NAVY, fontweight="bold", pad=13)

    right = fig.add_axes([0.68, 0.25, 0.27, 0.46])
    horizontal_bars(right, distribution, color=BLUE, wrap=25, max_x=110,
                    xlabel="Share of participants", annotation_size=8, bar_height=0.55)
    right.set_title("Participant-level result", loc="left", fontsize=10,
                    color=NAVY, fontweight="bold", pad=13)
    save(fig, FIGURES[3])

    # 05 — rating summary only; never expose the detailed star distribution.
    rating = read("rating_summary_public.csv").set_index("metric")["value"]
    mean_text = str(rating.loc["Mean rating (rounded to one decimal)"])
    mean = float(mean_text.split("/")[0].strip())
    median = float(str(rating.loc["Median rating"]))
    fig = canvas(
        "Evaluation of the educational guidance",
        "A single five-star item asked whether the guidance was clear and useful · Valid respondents: 82",
        "Only summary statistics are published. Detailed star-rating frequencies are withheld under the minimum-cell rule. Satisfaction ratings do not establish knowledge gain or behaviour change.",
    )
    ax = fig.add_axes([0.16, 0.40, 0.72, 0.18])
    ax.barh([0], [mean], color=AMBER, height=0.46, edgecolor="none", zorder=3)
    ax.set_xlim(0, 5.45)
    ax.set_xticks(np.arange(0, 5.1, 1))
    ax.set_xlabel("Mean rating on a five-star scale", fontsize=8.5, labelpad=9)
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.set_yticks([0])
    ax.set_yticklabels(["Mean score"])
    ax.tick_params(axis="both", length=0, labelsize=8)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.text(5.12, 0, f"{mean:.1f} / 5", va="center", ha="left",
            fontsize=10, color=NAVY, fontweight="bold")
    ax.axvline(median, color=BLUE, linewidth=2, ymin=0.28, ymax=0.72, zorder=4)
    fig.text(0.50, 0.245, "MEDIAN", ha="center", va="center",
             fontsize=9, color=MUTED, fontweight="bold")
    fig.text(0.50, 0.175, f"{median:g} / 5", ha="center", va="center",
             fontsize=24, color=BLUE, fontweight="bold")
    save(fig, FIGURES[4])

    actual = {path.name for path in OUT.glob("*.png")}
    expected = set(FIGURES)
    if actual != expected:
        raise RuntimeError(f"Unexpected figure set: {sorted(actual ^ expected)}")

    print(f"Generated {len(FIGURES)} public-safe figures in {OUT}")


if __name__ == "__main__":
    main()
