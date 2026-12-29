# Data Provenance and Reproducibility

## Source dataset

The analysis is based on an export from the project's Google Forms questionnaire containing **82 submissions** collected between **22 and 27 October 2026**. The export is stored locally by the project maintainer at `data/private/responses.xlsx` and is intentionally excluded from this public repository.

The questionnaire used voluntary recruitment and a convenience sample. The findings describe this group of respondents and are not statistically representative of the Brazilian population.

## Local execution record

The maintainer ran the full workflow locally against the original response workbook using `RUN_ANALYSIS.ps1`, reporting 82 rows loaded and zero exclusions for lack of affirmative consent.

The public release was then simplified: demographic breakdowns and response-completeness tables are no longer exported, and the figure generator creates five cybersecurity-awareness visualizations. The public pipeline — figure regeneration from the published CSVs plus the full test suite (12 tests) — has been rerun and passes, both in GitHub Actions and in a local verification on 29 December 2026. These runs validate the public artifacts, disclosure controls, and chart generation; they do not rerun the analysis against the private workbook, which remains local by design.

## Workflow

1. `analysis/scripts/analyze.py` reads the private workbook and writes detailed intermediate aggregates to `analysis/aggregated-data/`.
2. `analysis/scripts/sanitize_public_outputs.py` exports selected disclosure-controlled tables to `analysis/public-data/` and removes legacy demographic/completeness outputs.
3. `analysis/scripts/make_figures.py` reads only the public-safe CSVs and generates five figures in `results/figures/`.
4. The test suite checks selected parsing, aggregation and public-disclosure behavior.

## What the tests establish

Automated tests provide implementation checks for parsing, selected aggregation logic, public count thresholds and the published aggregate outputs. They do **not** constitute an independent audit of the original questionnaire responses or establish that the educational material caused learning or behavior change.

## Reproducing the outputs

Anyone can regenerate the five figures from the already-published, disclosure-controlled CSVs:

```bash
python -m pip install -r requirements.txt
python analysis/scripts/make_figures.py
```

Re-running the complete analysis requires authorized local access to the original Excel export. Place it at `data/private/responses.xlsx`, install the project dependencies listed in `requirements.txt`, and run `RUN_ANALYSIS.ps1` on Windows PowerShell. The raw workbook and detailed intermediate aggregates are not distributed because they contain or may expose participant-level information.

Readers can inspect the analysis code and reproduce the visualizations from the public tables, but cannot independently recompute the underlying statistics from raw responses using this repository alone.

## Privacy and publication scope

The project author confirms that faculty authorization for publication of aggregated findings was obtained. The repository publishes selected disclosure-controlled aggregate tables and figures only. It does not publish the original workbook, respondent-level records, exact timestamps, demographic breakdowns, response-completeness tables, raw occupation answers or free-text responses.

The original Apps Script is intentionally not published. It contains the Google Form ID and a conditional `deleteAllResponses()` operation that can irreversibly delete stored responses. The public release is not presented as an independent third-party audit or formal research ethics review.
