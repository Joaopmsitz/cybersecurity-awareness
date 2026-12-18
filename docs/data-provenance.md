# Data Provenance and Reproducibility

## Source dataset

The analysis is based on an export from the project's Google Forms questionnaire containing **82 submissions** collected between **22 and 27 October 2026**. The export is stored locally by the project maintainer at `data/private/responses.xlsx` and is intentionally excluded from this public repository.

The questionnaire used voluntary recruitment and a convenience sample. The findings describe this group of respondents and are not statistically representative of the Brazilian population.

## Local execution record

The maintainer ran the complete workflow locally against the original response workbook using `RUN_ANALYSIS.ps1`. The recorded run reported:

- **82** rows loaded and analysed;
- **0** rows excluded for lack of affirmative consent;
- successful disclosure sanitisation of the detailed local aggregates;
- **7** public figures generated from `analysis/public-data/`; and
- **10** automated unit tests passing.

The workflow is implemented in the repository:

1. `analysis/scripts/analyze.py` reads the private workbook and writes detailed intermediate aggregates to `analysis/aggregated-data/`.
2. `analysis/scripts/sanitize_public_outputs.py` converts those local aggregates into disclosure-controlled files in `analysis/public-data/`.
3. `analysis/scripts/make_figures.py` reads only the public-safe CSVs and generates the seven figures in `results/figures/`.
4. The test suite checks selected parsing, aggregation and disclosure-control behaviour.

The public CSVs and figures in the current repository are the outputs of this local workflow. A prior review note stated that the workbook was unavailable during that separate review session and that the first package relied on transcribed results. That was a limitation of the review at that point; it was superseded by the subsequent local end-to-end run against the original workbook.

## What the tests establish

The automated tests provide implementation checks for helper functions, parsing, selected aggregation logic and disclosure rules. They do **not** constitute an independent audit of the original questionnaire responses, verify participants' identities, or establish that the educational material caused learning or behaviour change.

## Reproducing the outputs

Anyone can regenerate the seven figures from the already-published, disclosure-controlled CSVs:

```bash
python -m pip install -r requirements.txt
python analysis/scripts/make_figures.py
```

Re-running the complete analysis requires authorised local access to the original Excel export. Place it at `data/private/responses.xlsx`, install the project dependencies listed in `requirements.txt`, and run `RUN_ANALYSIS.ps1` on Windows PowerShell. The raw workbook and detailed intermediate aggregates are not distributed because they contain or may expose participant-level information.

This means readers can inspect the analysis code and reproduce the visualisations from the public tables, but cannot independently recompute the underlying statistics from raw responses using this repository alone.

## Privacy and publication scope

The project author confirms that faculty authorisation for publication of the aggregated findings was obtained. The repository publishes disclosure-controlled aggregate tables and figures only. It does not publish the original workbook, respondent-level records, exact timestamps, exact ages, raw occupation answers, free-text responses or private intermediate aggregates.

The original Apps Script is intentionally not published. It contains the Google Form ID and a conditional `deleteAllResponses()` operation that can irreversibly delete stored responses. The public release is not presented as an independent third-party audit or formal research ethics review.
