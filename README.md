# Cybersecurity Awareness

## Digital Safety in Everyday Life: Recognizing Scams and Protecting Yourself

[![Public data and figure checks](https://github.com/Joaopmsitz/cybersecurity-awareness/actions/workflows/public-data-checks.yml/badge.svg)](https://github.com/Joaopmsitz/cybersecurity-awareness/actions/workflows/public-data-checks.yml)

An applied cybersecurity-awareness project combining phishing education, practical social-engineering scenarios, Google Forms automation, and privacy-conscious Python analysis.

## Context

This project was developed as a university extension activity (*projeto de extensão*) at **Centro Universitário de Imperatriz — UniFacimp Wyden**, for the Systems Analysis and Development (ADS) course, discipline *Sistemas de Informação e Sociedade* (Information Systems and Society). The questionnaire — "Segurança Digital no Dia a Dia: Como se Proteger contra Phishing e Outros Golpes Digitais" — was delivered **in Portuguese** to family members and people close to the local community in Imperatriz, Brazil. The repository documentation is in English for portfolio purposes; the [questionnaire itself](https://forms.gle/LzGZymRPoRMbePrU9) remains in Portuguese, as delivered to participants.

## Project at a glance

| | |
|---|---|
| **Responses analyzed** | 82 voluntary submissions |
| **Collection period** | 22–27 October 2026 |
| **Practical scenarios** | 4 |
| **Core technologies** | Python, pandas, matplotlib, Google Forms and Google Apps Script |
| **Deliverables** | Automated analysis pipeline, disclosure-controlled datasets and 5 visualizations |

## What I built

- **Awareness questionnaire:** created an educational flow ([try the questionnaire](https://forms.gle/LzGZymRPoRMbePrU9) — in Portuguese; the published dataset is the October 2026 snapshot, and any new responses are not included in the analysis) covering phishing, suspicious links, impersonation, fake online stores, fraudulent Pix requests and verification-code scams.
- **Google Forms automation:** used Apps Script (`FormApp`) and `LockService` to update a section of an existing form, position a multiple-choice question and configure a five-star rating item.
- **Python analysis pipeline:** processed the original Excel export locally, generated aggregate outputs, applied disclosure controls and produced reproducible charts.
- **Privacy-conscious publication:** kept the source workbook, detailed intermediate aggregates, raw answers and the original form-modification script outside the public repository.

## Selected findings

> Note: the educational guidance came before the practical scenarios and no comparable pre-test was collected, so scenario results describe post-guidance questionnaire choices — they do not establish learning gains or real-world competence.

| Finding | Result |
|---|---:|
| Had never heard of the term *phishing* | **42.7%** (35/82) |
| Reported knowing what phishing means | **39.0%** (32/82) |
| Selected WhatsApp as a channel for receiving messages with links | **78.0%** (64/82) |
| Security-conscious choices across four scenarios | **95.4%** (313/328 answer opportunities) |
| Selected the intended security-conscious choice in all four scenarios | **92.7%** (76/82) |
| Mean rating for the educational guidance | **4.9/5** (median: 5) |

The scenario denominator represents 82 participants answering four scenarios each, not 328 different people.

## Visual results

### Phishing awareness
![Phishing awareness](results/figures/fig02_phishing_awareness.png)

### Suspicious-message indicators
![Suspicious-message indicators](results/figures/fig03_suspicious_indicators.png)

### Practical scenarios
![Practical scenarios](results/figures/fig04_practical_scenarios.png)

The repository also includes visualizations of [communication channels](results/figures/fig01_communication_channels.png) and [guidance evaluation](results/figures/fig05_guidance_evaluation.png).

## Technology stack

| Technology | Application |
|---|---|
| **Python** | Data processing and automation |
| **pandas / NumPy** | Data cleaning, aggregation and calculations |
| **matplotlib** | Reproducible visualizations |
| **Google Forms** | Questionnaire delivery and response collection |
| **Google Apps Script** | Targeted updates to the existing form |
| **Git / GitHub** | Version control and documentation |

## Repository structure

~~~text
cybersecurity-awareness/
├── analysis/
│   ├── public-data/       # Disclosure-controlled aggregate outputs
│   └── scripts/           # Analysis, sanitization, charts and tests
├── docs/                  # Methodology, findings, implementation and privacy
├── results/
│   └── figures/           # Five published visualizations
├── README.md
├── RUN_ANALYSIS.ps1       # Full local workflow (maintainer)
└── requirements.txt
~~~

## Reproducing the outputs

Install the dependencies:

~~~bash
python -m pip install -r requirements.txt
~~~

Regenerate the five public figures from the published aggregate CSVs:

~~~bash
python analysis/scripts/make_figures.py
~~~

To rerun the full workflow on Windows, the maintainer must place the original workbook at `data/private/responses.xlsx` (excluded by `.gitignore`) and run:

~~~powershell
.\RUN_ANALYSIS.ps1
~~~

The full process reads the private workbook, creates detailed local aggregates, sanitizes the public outputs, regenerates the figures and runs the test suite. The workbook and detailed aggregates are not distributed, so external readers can reproduce the charts from the public CSVs but cannot independently recompute the underlying statistics from raw responses.

## Methodological limitations

- The sample was voluntary and non-probabilistic; results cannot be generalized to the Brazilian population.
- No comparable pre-intervention measurement was collected.
- The scenarios were hypothetical and do not measure behavior during a real scam.
- Wording and answer-position cues may have influenced choices.
- The five-star item combines clarity and usefulness into one rating.

## Privacy and responsible publication

The project author confirms faculty authorization for publication of the **aggregated findings**. Public outputs omit respondent-level records, exact timestamps, exact ages, occupation breakdowns, response-completeness tables and free-text answers. A minimum public cell-size rule of five is applied to published count tables.

The original Apps Script is not included because it contains the private Google Form ID and a conditional `deleteAllResponses()` operation that can irreversibly delete stored responses. Its implementation is described without exposing executable form-modification code.

## Further documentation

- [Methodology](docs/methodology.md)
- [Findings](docs/findings.md)
- [Implementation](docs/implementation.md)
- [Data provenance and reproducibility](docs/data-provenance.md)
- [Privacy and ethics](docs/privacy-and-ethics.md)

## Contact

[LinkedIn](https://www.linkedin.com/in/joaopmsitz) · [GitHub](https://github.com/Joaopmsitz)

---

*University extension project (UniFacimp Wyden) — questionnaire in Portuguese, documentation in English.*
