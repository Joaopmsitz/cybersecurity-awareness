# Implementation

## Google Forms

Google Forms was used to deliver the questionnaire and collect responses. The form included participant consent, optional profile questions, self-reported awareness items, multiple-selection questions, educational guidance, practical scenarios, and a final star-rating item.

## Google Apps Script

The project used a targeted Google Apps Script updater for an existing Google Form, not a form generator. It used the Forms Service (`FormApp`) to locate Section 5, identify anchor questions, create or update a fake-store multiple-choice item, position it, replace a linear scale with a native five-star `RatingItem`, and validate the result. `LockService` was used as a concurrency guard.

The original script contains the private Google Form ID and a conditional call to `form.deleteAllResponses()`. This operation permanently deletes responses stored in Google Forms and must not be exposed in a public code sample or run casually. The script is intentionally not included in this repository; only its behaviour is documented.

## Analysis and figures

The project contains a private-data analysis stage and a separate public-output stage. Detailed aggregates are written locally; the disclosure-control step removes or combines low-frequency cells before anything is copied to the public output directory. The seven figures in `results/figures/` are generated only from the public-safe CSV files.

Install all project dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

To regenerate the public figures:

```bash
python analysis/scripts/make_figures.py
```

To rerun the full local pipeline on Windows, keep the original response workbook in the ignored `data/private/` directory and run:

```powershell
.\RUN_ANALYSIS.ps1
```

The private response workbook and any private occupation mapping must remain in a git-ignored local directory. The public figure generator must never read the private workbook.
