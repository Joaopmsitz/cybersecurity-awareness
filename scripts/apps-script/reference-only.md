# Reference-only implementation notes

The original private automation can be represented conceptually as the following workflow:

1. Acquire a script lock.
2. Open the existing form using the private Form ID.
3. Locate the practical section by its page-break title.
4. Locate the family-Pix and verification-code questions as ordering anchors.
5. Create or update the fake-store multiple-choice question.
6. Move the question between the anchors.
7. Configure the final evaluation as a five-star rating item.
8. Validate all relevant item properties and final ordering.

The original implementation used the Google Apps Script Forms Service (`FormApp`) and `LockService`. This markdown is descriptive pseudocode only. It contains no function body that can be executed against a live form.
