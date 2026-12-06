<!--
generated_by: /idea-feature-mockup
generated_at: 2026-11-28
feature_id: documents
derived_from:
  - mockups/documents/MOCKUP.md
  - screens/documents/ui.yaml
-->

# Figma prompts — Documents

Use the Mifos X Field Officer library (Outfit, indigo `primary`). One frame per variant at 390 × 844,
plus a 1024-wide frame for content. Tokens by role; no raw hex.

1. **Documents / loading** — pushed screen, back arrow, title "Documents", subtitle "Loan 000000412".
   Toolbar (search, sort, grid/list). Four skeleton cards matching the content card anatomy.
2. **Documents / content** — as MOCKUP.md › content: count badge 6, category chips with coloured dots,
   six document cards (number + type badges, title, category pill, start-truncated monospace file
   name + size, View / Download / More), and an extended "Upload documents" FAB at the bottom end.
   No delete icon on cards. Add component variants for the More menu (Edit details, Replace file,
   Delete), the Edit details bottom sheet, the delete bottom sheet naming the document, and the
   refusal snackbar ("Couldn't delete {title}: {reason}").
3. **Documents / empty** — centred folder icon, "No documents yet", centred supporting line, outlined
   "Upload documents" tile; no FAB.
4. **Documents / error** — centred alert icon, "Couldn't load documents", one Retry button.
5. **Documents / offline** — offline banner under the bar, cached cards; 01 and 18 marked "Saved" with
   enabled actions, others disabled; no FAB.
6. **Documents / content (wide 1024)** — three-column grid, chips on one line, toolbar search widened,
   FAB at the bottom end of the content column.
