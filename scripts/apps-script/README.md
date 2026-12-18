# Google Apps Script Documentation

This directory documents the project's Google Apps Script automation. It deliberately does **not** contain an executable `.gs` file.

The private source script updated Section 5 of an existing Google Form. It did not create the entire form. Its documented operations included:

- `FormApp.openById()` to access an existing form;
- `LockService.getScriptLock()` to avoid concurrent executions;
- locating a `PAGE_BREAK` section;
- identifying anchor questions about a family member requesting Pix and a verification code;
- creating or updating a `MultipleChoiceItem` about a suspicious online store;
- repositioning the item with `moveItem()`;
- configuring a five-star `RatingItem`;
- validating the final item types, options, required status, and order.

The original script included conditional `deleteAllResponses()` when replacing the evaluation question while responses existed. That action is irreversible in Google Forms. The private original and its real Form ID must remain outside this public repository.

For safety, the repository publishes documentation only. Do not add a working form updater or real Form ID to this directory.
