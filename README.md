# Cybersecurity Awareness: Digital Safety in Everyday Life

An independent cybersecurity-awareness project focused on phishing, digital fraud, social engineering, and safer everyday online behaviour.

The project combines an educational Google Forms questionnaire, practical scam scenarios, targeted Google Apps Script automation, and descriptive analysis of **82 voluntary participant responses** collected from **22–27 October 2026**.

> **Publication note:** the aggregate outputs in this review package apply a minimum public cell-size rule of five. Before publishing the repository, confirm that the participant information and consent process permits public dissemination of aggregated findings. The recorded consent was for academic participation/use; broader public disclosure has not been independently confirmed.

## Project objectives

- Raise awareness of phishing, suspicious links, impersonation, fake online stores, urgent payment requests, and verification-code scams.
- Present practical scenarios based on common social-engineering patterns.
- Describe participants' reported awareness, selected warning signs, and responses to hypothetical scenarios.
- Document targeted Google Forms automation using Google Apps Script (`FormApp`).
- Build a repeatable Python workflow for aggregate analysis and privacy-conscious visualization.

## Technologies

| Technology | Role |
|---|---|
| Google Forms | Questionnaire delivery and response collection |
| Google Apps Script / JavaScript | Targeted updates to an existing form using `FormApp` |
| Python | Statistical processing and chart generation |
| pandas | Tabular data processing |
| matplotlib | Reproducible charts |
| Git | Version control and project organization |

## Selected findings

- **82** voluntary submissions were retained; no submission was excluded by timestamp.
- **42.7%** reported that they had never heard of phishing; **39.0%** said they knew what the term meant.
- WhatsApp was the most frequently selected channel for receiving messages containing links (**78.0%**, multiple selection).
- Across the four practical scenarios, **313 of 328 response opportunities (95.4%)** were answered with the project-defined security-conscious option. This is not a participant count and does not demonstrate real-world competence.
- The mean guidance rating was **4.9/5** (rounded to one decimal); the median was **5**. The detailed star distribution is withheld under the public disclosure rules.

See [the findings](docs/findings.md) and [the figures](results/figures/).

## Visualizations

![Participant profile](results/figures/fig01_participant_profile.png)
![Age distribution](results/figures/fig02_age_groups.png)
![Communication channels](results/figures/fig03_communication_channels.png)
![Phishing awareness](results/figures/fig04_phishing_awareness.png)
![Suspicious indicators](results/figures/fig05_suspicious_indicators.png)
![Practical scenarios](results/figures/fig06_practical_scenarios.png)
![Guidance evaluation](results/figures/fig07_guidance_evaluation.png)

## Repository structure

```text
cybersecurity-awareness/
├── README.md
├── docs/
│   ├── methodology.md
│   ├── implementation.md
│   ├── findings.md
│   ├── privacy-and-ethics.md
│   └── review-notes.md
├── scripts/
│   └── apps-script/
│       ├── README.md
│       └── reference-only.md
├── analysis/
│   ├── public-data/
│   └── scripts/
│       ├── sanitize_public_outputs.py
│       └── make_figures.py
├── results/
│   └── figures/
└── .gitignore
```

## Reproducing the public figures

The figures in this package are generated only from disclosure-controlled aggregate CSVs. They do not require the private response workbook.

```bash
python -m pip install -r requirements.txt
python analysis/scripts/make_figures.py
```

To rebuild public aggregates from the full private analysis, first run the private analysis in your local repository, then run:

```bash
python analysis/scripts/sanitize_public_outputs.py
python analysis/scripts/make_figures.py
```

The source workbook belongs in a private, git-ignored directory such as `data/private/`. Never commit the raw workbook, unredacted exports, private occupation map, timestamps, or individual response records. The private-analysis script must be reviewed locally before execution; this package does not include or execute the raw-data analysis stage.

## Methodological limitations

This was a voluntary, non-probability sample described in the project plan as family members and people close to the local community. Results are descriptive and cannot be generalized to the Brazilian population. The educational section preceded the practical scenarios, but no comparable pre-intervention measurement was collected; therefore, the results do not establish learning gains. The scenario options may also contain wording or position cues. The five-star item combines clarity and usefulness into a single question.

## Privacy and release status

The public tables omit categories below five participants and avoid complementary disclosures. Exact timestamps, exact ages, raw occupation strings, free-text responses, and respondent-level data are not included. The original Apps Script is not included as executable source; only its documented scope is provided.

**Do not publish until public disclosure of aggregated results has been confirmed as compatible with the information given to participants and any applicable academic requirements.**
