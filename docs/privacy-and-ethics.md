# Privacy and Ethics

## Data minimization

The source questionnaire included optional age, occupation, and internet-use questions. The public repository contains no respondent-level records, exact timestamps, exact ages, raw occupation strings, free-text answers, response IDs, contact details, Google Form IDs, credentials, or hashes of the private workbook.

## Public cell-size threshold

A minimum of **five participants per publicly reported category** is applied. Small multiple-selection categories are omitted. For exhaustive or complementary categories, complementary suppression is used where necessary so a hidden small count cannot be reconstructed from the denominator. Age bands and occupation groups are merged before publication. No demographic cross-tabulations are published.

Scenario-level secure/other counts are not published because the complementary non-secure cells are below five in several scenarios. The public report instead shows the combined total across four scenarios and a participant-level grouped distribution with categories that meet the threshold. The detailed rating distribution and positive-rating count are withheld for the same reason.

## Minors

The dataset includes participants under 18. The public outputs do not publish exact ages or age-based performance/rating comparisons. The age band is reported only as an aggregate group with at least five participants. No attempt is made to identify individual respondents.

## Consent and publication scope

The recorded consent response indicates agreement to participate in an academic activity and use of responses for academic purposes. This does not automatically establish permission for unrestricted public posting on GitHub. Before public release, the author should confirm that the participant information and consent wording, academic supervisor/institutional requirements, and any rules applicable to minors permit publication of non-identifying aggregate results.

No institutional ethics approval, parental consent, or broader publication authorization is claimed here because such confirmation was not provided in the materials reviewed.

## Apps Script safety

The private original Apps Script is not included. The public repository contains documentation only. This avoids exposing the Form ID and prevents a copied script from modifying a live form. The original script's conditional `deleteAllResponses()` operation is documented as irreversible and is not reproduced in public code.

## Release status

**Hold public release until permission to publish aggregate results has been confirmed.** The files in this review package are prepared for local review; the original response workbook must remain private.
