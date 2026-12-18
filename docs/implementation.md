# Implementation

## Google Forms

Google Forms was used to deliver the questionnaire and collect responses. The form included participant consent, optional profile questions, self-reported awareness items, multiple-selection questions, educational guidance, practical scenarios, and a final star-rating item.

## Google Apps Script

The supplied Apps Script was a targeted updater for an existing Google Form, not a form generator. It used the Forms Service (`FormApp`) to locate Section 5, identify anchor questions, create or update a fake-store multiple-choice item, position it, replace a linear scale with a native five-star `RatingItem`, and validate the result. `LockService` was used as a concurrency guard.

The original script included conditional response deletion through `deleteAllResponses()` when replacing the evaluation question. This is destructive and is not part of the public code artifact. The repository intentionally documents the automation rather than publishing an executable form-modification script.

## Analysis and figures

The final statistical analysis was originally prepared with Python, pandas, and matplotlib. The project contains a private-data analysis stage and a separate public-output stage. Detailed aggregates are written locally; the disclosure-control step removes or combines low-frequency cells before anything is copied to the public output directory. The seven figures in `results/figures/` are generated only from the public-safe CSV files.

To regenerate the figures:

```bash
python -m pip install -r requirements.txt
python analysis/scripts/make_figures.py
```

To sanitize fresh outputs from the private analysis:

```bash
python analysis/scripts/sanitize_public_outputs.py
python analysis/scripts/make_figures.py
```

The private response workbook and any private occupation mapping must remain in a git-ignored local directory. The public figure generator must never read the private workbook.
