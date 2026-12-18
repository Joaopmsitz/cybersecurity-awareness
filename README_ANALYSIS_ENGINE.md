# Private analysis engine

This package supplies the missing local analysis stage for the `cybersecurity-awareness` repository.

## Files

- `analysis/scripts/config.py`: Google Forms column aliases, answer labels and scenario answer key.
- `analysis/scripts/helpers.py`: normalization, matching, parsing and small-cell aggregation helpers.
- `analysis/scripts/analyze.py`: reads the private workbook and writes detailed aggregates locally.
- `analysis/scripts/inspect_headers.py`: prints column headers only; it never prints participant responses.
- `analysis/scripts/test_analysis_engine.py`: unit tests for the analysis helpers.
- `RUN_ANALYSIS.ps1`: runs private analysis, the repository's existing sanitizer, figure generation, and tests.

## Expected private input

`data/private/responses.xlsx`

The workbook is opened read-only. The analysis script does not delete, modify, or rewrite it. It does not export names, raw text answers, timestamps, exact ages, or respondent-level rows.

## Install dependencies

From the repository root:

```powershell
python -m pip install pandas numpy openpyxl matplotlib
```

## Run

```powershell
.\RUN_ANALYSIS.ps1
```

Or run only the private analysis stage:

```powershell
python analysis/scripts/analyze.py
```

Detailed private aggregates are written to `analysis/aggregated-data/`. Keep this directory out of Git. The repository's existing `sanitize_public_outputs.py` is then expected to convert those detailed outputs into the controlled files under `analysis/public-data/`.

## Important review notes

1. The pipeline applies no row exclusions by default. It retains every row with affirmative consent. It does not exclude responses based on timestamp.
2. The four answer-key options are C, C, C and B, respectively. The script verifies that the configured letter matches the expected option text before calculating scenario results.
3. Age groups are merged where a group has fewer than five respondents. Small occupation categories are merged into `Other`.
4. The automatic occupation keywords are only a starting point. For publication-quality occupation categories, prepare a **private** `data/private/occupation_map.csv` with columns `normalised_text,category`, review the coding, and keep that file out of Git.
5. The detailed aggregate directory is still private. Do not copy it to GitHub. Run the project's sanitizer and inspect every resulting public CSV and figure.
6. This engine was reconstructed from the questionnaire wording and analysis code available in the conversation. The actual local workbook was not available here for an end-to-end run. The first execution must therefore be checked for header/answer wording mismatches. `inspect_headers.py` prints headers only if configuration needs adjustment.
7. Public release of aggregate results still requires confirmation that the participant information/consent and academic requirements permit it.
