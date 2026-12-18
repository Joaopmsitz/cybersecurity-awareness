# Review Notes and Provenance

## What this review package changes

- Replaces detailed public scenario tables with an aggregate across all four scenarios and a threshold-safe participant-level grouping.
- Removes low-frequency channel and warning-sign categories from public tables and charts.
- Removes exact contradictory-response counts and exclusion-adjusted counts.
- Suppresses the detailed star-rating distribution and the 4–5-star positive count; only mean (rounded to one decimal) and median remain.
- Removes private source-file hashes from public metadata.
- Replaces an executable sanitized Apps Script with documentation-only material.
- Uses the project plan's documented sequence: educational guidance precedes the practical scenarios.
- Keeps the sample description conservative and describes the project as voluntary convenience sampling, consistent with the plan's intended recruitment among family and people close to the local community.

## Provenance limitation

The raw 82-row Excel response workbook and the full project directory were not attached to this editing session. The counts in `analysis/public-data/` and the figures were reconstructed from the completed results transcribed by the author from the Claude output. The arithmetic has been checked against those transcribed totals, but the raw workbook was not independently reprocessed here.

The source project plan and form export text available in the Library were used to confirm the intended sequence and sample context. The project plan states that the practical scenarios follow the educational section. The source workbook remains necessary to re-run and independently validate the private-data analysis.

## Required local integration checks

1. Compare the public CSVs with the latest local private analysis outputs.
2. Run `sanitize_public_outputs.py` against the actual `analysis/aggregated-data/` from the private analysis.
3. Regenerate the seven figures and compare them with the included outputs.
4. Ensure `analysis/aggregated-data/`, `data/private/`, raw exports, and any occupation map remain ignored by Git.
5. Remove any existing executable `.gs` file from the public repository; retain only the documentation under `scripts/apps-script/`.
6. Confirm academic/publication authorization before pushing the repository.

## No live systems accessed

No Google Form was opened, modified, or executed during this review. No original workbook or original Apps Script was modified.

7. Replace the existing `analysis/scripts/make_figures.py` with the file in this package. The replacement reads only `analysis/public-data/`; do not run the old figure generator against detailed aggregates.


## Script syntax issue observed in the supplied sanitized copy

The Apps Script text pasted for review contains an incomplete `posicionarDepoisDe_()` function. After calculating `origem`, it contains an orphaned ternary fragment (`? referencia : referencia + 1;`) without the preceding `const destino = origem < referencia` expression, and then calls `form.moveItem(origem, destino)` although `destino` is not defined in the shown function. Treat that pasted public copy as invalid and do not execute or publish it. The private original was not modified. The public package omits executable Apps Script entirely.
