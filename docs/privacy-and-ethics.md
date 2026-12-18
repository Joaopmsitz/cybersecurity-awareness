# Privacy and Ethics

## Data minimisation

The source questionnaire included optional age, occupation, and internet-use questions. The public repository contains no respondent-level records, exact timestamps, exact ages, raw occupation strings, free-text answers, response IDs, contact details, Google Form IDs, credentials, or hashes of the private workbook.

## Public cell-size threshold

A minimum of **five participants per publicly reported category** is applied. Small multiple-selection categories are omitted. For exhaustive or complementary categories, complementary suppression is used where necessary so a hidden small count cannot be reconstructed from the denominator. Age bands and occupation groups are merged before publication. No demographic cross-tabulations are published.

Scenario-level secure/other counts are not published because the complementary non-secure cells are below five in several scenarios. The public report instead shows the combined total across four scenarios and a participant-level grouped distribution with categories that meet the threshold. The detailed rating distribution and positive-rating count are withheld for the same reason.

## Minors

The dataset includes participants under 18. The public outputs do not publish exact ages or age-based performance/rating comparisons. The age band is reported only as an aggregate group with at least five participants. No attempt is made to identify individual respondents.

## Consent and publication scope

The project author confirms that faculty authorisation for public dissemination of the **aggregated findings** was obtained. The public repository is limited to disclosure-controlled tables and charts. This confirmation is not an authorisation to publish the raw workbook, individual responses, exact timestamps, free-text answers or other respondent-level information.

This repository does not claim a separate formal research ethics committee review, parental consent documentation, or permission to release identifiable data. The original workbook remains private.

## Apps Script safety

The private original Apps Script is not included. The public repository contains documentation only. This avoids exposing the Form ID and prevents a copied script from modifying a live form. The original script's conditional `deleteAllResponses()` operation is documented as irreversible and is not reproduced in public code.

## Release status

The public repository contains aggregated, disclosure-controlled outputs only. The author-confirmed faculty authorisation applies to publication of those aggregate findings. The original response workbook, detailed intermediate aggregates, private occupation mapping and any respondent-level exports must remain outside GitHub.
