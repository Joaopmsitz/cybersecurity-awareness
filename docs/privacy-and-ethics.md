# Privacy and Ethics

## Data minimisation

The source questionnaire included optional demographic and other profile questions. The public repository contains no respondent-level records, exact timestamps, exact ages, raw occupation strings, free-text answers, response IDs, contact details, Google Form IDs, credentials, or hashes of the private workbook.

Demographic breakdowns and response-completeness tables are intentionally excluded from the public release. They are not required to communicate the project's cybersecurity-awareness findings and can expose unnecessary participant information.

## Public cell-size threshold

A minimum of **five participants per publicly reported count category** is applied. Small multiple-selection categories are omitted. For exhaustive or complementary categories, complementary suppression is used where necessary so a hidden small count cannot be reconstructed from the denominator. No demographic cross-tabulations are published.

Scenario-level secure/other counts are not published because the complementary non-security-conscious cells are below five in several scenarios. The public report instead shows the combined total across all four scenarios and a participant-level grouped distribution with categories that meet the threshold. The detailed rating distribution and positive-rating count are withheld for the same reason.

## Minors

The dataset includes participants under 18. The public release does not include age bands, exact ages, age-based performance comparisons, or demographic cross-tabulations. No attempt is made to identify individual respondents.

## Consent and publication scope

The project author confirms that faculty authorisation for public dissemination of the **aggregated findings** was obtained. The public repository is limited to disclosure-controlled tables and charts. This confirmation is not an authorisation to publish the raw workbook, individual responses, exact timestamps, free-text answers or other respondent-level information.

This repository does not claim a separate formal research ethics committee review, parental consent documentation, or permission to release identifiable data. The original workbook remains private.

## Apps Script safety

The private original Apps Script is not included. It contains the private Google Form ID and a conditional `deleteAllResponses()` operation that can irreversibly delete responses stored in Google Forms. The public repository describes the implementation without publishing executable form-modification code.

## Release scope

The public repository contains selected aggregated, disclosure-controlled outputs only. The original response workbook, detailed intermediate aggregates, private occupation mapping and any respondent-level exports must remain outside GitHub.
