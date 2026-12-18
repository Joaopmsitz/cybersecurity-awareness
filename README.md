# Cybersecurity Awareness
## Digital Safety in Everyday Life: Recognizing Scams and Protecting Yourself

An applied cybersecurity-awareness project developed around the educational initiative **“Cópia de Segurança Digital no Dia a Dia: Como Reconhecer Golpes e se Proteger”** (*Digital Safety in Everyday Life: How to Recognize Scams and Protect Yourself*).

The project turns common online-fraud patterns into practical learning material and a structured questionnaire. It combines **Google Forms**, targeted **Google Apps Script** automation, and a reproducible **Python** workflow for descriptive analysis and privacy-conscious reporting.

**Project snapshot**

| | |
|---|---|
| **Focus** | Phishing, social engineering, suspicious links, impersonation and digital scams |
| **Questionnaire** | Google Forms, with educational guidance and four practical scenarios |
| **Responses analysed** | 82 voluntary participant submissions |
| **Collection period** | 22–27 October 2026 |
| **Analysis** | Descriptive statistics, aggregate reporting and disclosure control |
| **Main tools** | Python, pandas, matplotlib, Google Forms, Google Apps Script and Git |

> **Scope:** These findings describe the people who voluntarily answered this questionnaire. They are not representative estimates for the Brazilian population and should not be interpreted as proof of learning gains or real-world cybersecurity competence.

## Project objectives

- Explain how phishing and social-engineering attempts use urgency, impersonation, suspicious links, fake offers and requests for money or verification codes.
- Help participants identify warning signs in everyday digital communications.
- Use realistic, hypothetical situations to let participants consider safer responses.
- Document targeted automation used to update an existing Google Form.
- Analyse the collected responses with a repeatable Python workflow while keeping participant-level information private.

## What I built

### 1. Educational questionnaire and practical scenarios

Designed and delivered an online questionnaire covering digital habits, familiarity with phishing, suspicious-message indicators and everyday account-safety practices. The educational guidance was presented before four practical scenarios involving:

- A bank message containing an urgent link.
- A family-member impersonation attempt requesting a Pix transfer.
- A suspicious online store.
- A request to share a verification code.

The scenarios were designed to assess which options participants selected after reading the guidance. They are hypothetical situations, not simulations of actual user behaviour during a live scam.

### 2. Targeted Google Forms automation

Used **Google Apps Script (FormApp)** to make controlled updates to an existing form, including managing a question in a specific section and configuring a native five-star rating item. **LockService** was used as a concurrency guard.

The automation was targeted maintenance, not a script that generated the entire form. The repository documents the implementation rather than distributing an executable form-modification script.

### 3. Python analysis and privacy-aware reporting

Built a multi-stage workflow using **Python, pandas and matplotlib**:

1. Read the original response workbook from a local, private directory.
2. Standardise and analyse questionnaire responses using question-specific valid denominators.
3. Produce detailed intermediate aggregates locally.
4. Apply disclosure controls before preparing public tables.
5. Generate the seven published figures from the public-safe aggregate data.
6. Run automated tests on analysis helpers and public outputs.

Public demographic categories are merged or omitted when they contain fewer than five participants. Complementary suppression is also applied where a small category could otherwise be inferred from totals. No respondent-level records, exact timestamps, exact ages, raw occupation answers or free-text responses are published.

## Selected findings

The analysis retained **all 82 submissions**. Optional questions have different denominators, so each percentage should be read with its corresponding base.

| Finding | Result |
|---|---:|
| Participants who had never heard of the term *phishing* | **42.7%** (35/82) |
| Participants who said they knew what phishing means | **39.0%** (32/82) |
| Participants who selected WhatsApp as a channel for receiving messages with links | **78.0%** (64/82) |
| Security-conscious selections across the four scenarios | **95.4%** (313/328 response opportunities) |
| Participants who selected the intended security-conscious option in all four scenarios | **92.7%** (76/82) |
| Mean rating for the educational guidance | **4.9/5**; median **5** |

**How to interpret the scenario result:** 313/328 is a count of response opportunities (82 participants × 4 scenarios), not 328 people. The scenarios came after the educational guidance, and there was no comparable pre-test. The result therefore describes post-guidance questionnaire choices; it does not establish that the material caused learning or changed real-world behaviour.

More detail, denominators and interpretation notes are available in [the findings report](docs/findings.md).

## Visual results

### Participant profile
![Participant profile](results/figures/fig01_participant_profile.png)

### Age distribution
![Age distribution](results/figures/fig02_age_groups.png)

### Communication channels
![Communication channels](results/figures/fig03_communication_channels.png)

### Phishing awareness
![Phishing awareness](results/figures/fig04_phishing_awareness.png)

### Suspicious-message indicators
![Suspicious indicators](results/figures/fig05_suspicious_indicators.png)

### Practical scenarios
![Practical scenarios](results/figures/fig06_practical_scenarios.png)

### Evaluation of the guidance
![Guidance evaluation](results/figures/fig07_guidance_evaluation.png)

## Technology stack

| Technology | How it was used |
|---|---|
| **Google Forms** | Questionnaire delivery and response collection |
| **Google Apps Script (FormApp)** | Targeted updates to an existing form |
| **Python** | Data processing, analysis and automation |
| **pandas** | Data cleaning, aggregation and tabular outputs |
| **matplotlib** | Reproducible visualisations |
| **Git / GitHub** | Version control and project documentation |

## Repository guide

| Path | Contents |
|---|---|
| [analysis/scripts/](analysis/scripts/) | Analysis, disclosure sanitisation, figure generation and tests |
| [analysis/public-data/](analysis/public-data/) | Aggregated, disclosure-controlled CSV and JSON outputs |
| [results/figures/](results/figures/) | Seven published charts |
| [docs/methodology.md](docs/methodology.md) | Study design, collection sequence, denominators and limitations |
| [docs/findings.md](docs/findings.md) | Detailed descriptive results |
| [docs/data-provenance.md](docs/data-provenance.md) | Source dataset, local execution record and reproducibility limits |
| [docs/implementation.md](docs/implementation.md) | Google Forms, Apps Script and analysis implementation notes |
| [docs/privacy-and-ethics.md](docs/privacy-and-ethics.md) | Privacy and disclosure-control approach |
| [RUN_ANALYSIS.ps1](RUN_ANALYSIS.ps1) | One-command local workflow for the maintainer |
| [requirements.txt](requirements.txt) | Python dependencies for public figures and full local analysis |

## Data provenance and validation

The current public tables and seven figures were regenerated through the repository's local analysis workflow using the original Google Forms Excel export stored in the maintainer's private workspace. The recorded execution reported **82 rows loaded, zero excluded for lack of consent, seven figures generated and 10 automated tests passing**.

An earlier review note described a limitation in that separate review session: the original workbook was not available there, so the first review package had relied on transcribed results. That caveat was superseded by the subsequent local end-to-end execution against the original workbook. The current published workflow is documented in [Data Provenance and Reproducibility](docs/data-provenance.md).

The tests check selected parsing, aggregation and disclosure-control behaviour. Passing tests are useful implementation checks, not an independent audit of the original responses or proof of educational effectiveness. Because the source workbook is intentionally private, external readers can inspect the scripts and public outputs but cannot independently recompute the analysis without authorised access to the original data.

## Reproducing the outputs

Install the project dependencies:

~~~bash
python -m pip install -r requirements.txt
~~~

### Regenerate the public figures

The public figures are generated exclusively from the disclosure-controlled files in **analysis/public-data/**. The private response workbook is not required.

~~~bash
python analysis/scripts/make_figures.py
~~~

### Rebuild the analysis locally (maintainer workflow)

The full analysis workflow requires the original workbook, which is intentionally **not included** in this repository. Keep it at **data/private/responses.xlsx** on your local machine; that directory is excluded by **.gitignore**.

On Windows PowerShell:

~~~powershell
.\RUN_ANALYSIS.ps1
~~~

The script runs the private analysis, sanitises the aggregate outputs, regenerates the figures and executes the test suite. Do not upload the private workbook or the intermediate files in **analysis/aggregated-data/**.

## Methodological limitations

- **Voluntary convenience sample:** participants were not selected through probability sampling; results cannot be generalised to the wider population.
- **No baseline measurement:** there was no comparable pre-intervention test, so learning gains cannot be measured.
- **Hypothetical scenarios:** selected answers do not demonstrate how someone would behave during an actual scam.
- **Potential answer cues:** wording and option position may influence selections.
- **Single-item evaluation:** the five-star item combines clarity and usefulness and should be interpreted as a satisfaction measure.

These limitations are documented alongside the results rather than hidden behind the headline percentages.

## Privacy and responsible publication

The project author confirms that faculty authorisation for publication of the **aggregated findings** was obtained. This applies to the disclosure-controlled outputs in this repository; it does not authorise publication of raw responses or respondent-level information.

The original response workbook, private intermediate aggregates, private occupation mapping, exact timestamps, exact ages and free-text answers must remain local and must never be committed. The original Apps Script is not included because it contains the private Google Form ID and a conditional operation that can irreversibly delete stored form responses. Only its implementation is described in this repository.

For the full approach, see [Privacy and Ethics](docs/privacy-and-ethics.md).

---

*Developed as an independent applied cybersecurity-awareness project.*
