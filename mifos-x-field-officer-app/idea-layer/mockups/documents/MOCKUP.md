<!--
generated_by: /idea-feature-mockup
generated_at: 2026-11-28
feature_id: documents
derived_from:
  - screens/documents/ui.yaml
  - screens/documents/prompts/{loading,content,empty,error,offline}.md
  - design-system/design-tokens.yaml
  - design-system/app-shell.yaml
  - components.yaml
design_tier: stitch — mockups/documents/stitch/0{1..5}-documents-* is the tier-1 render of every variant below
-->

# MOCKUP — Documents

Pushed detail screen for one Fineract record's documents — the same screen for a client, loan, savings
account or group. Phone-first: one card per row on compact, two on medium (`md:`), three to four on
expanded (`lg:`), content capped near 1200dp. Tokens by role only: `primary`, `on-primary`,
`primary-container`, `on-primary-container`, `tertiary-container`, `error-container`, `surface`,
`surface-variant`, `on-surface`, `on-surface-variant`, `outline`; type `title-large` / `title-medium` /
`body-medium` / `label-small`; spacing `gap.sm` / `gap.md` / `gap.lg`.

**Shell (every variant):** `top_app_bar` with a leading back arrow, title "Documents", subtitle with the
parent record ("Loan 000000412", "Client 3", …), no trailing actions. No bottom navigation, no rail.
The only floating element is the content state's Upload FAB.

## Variant: loading

- top_app_bar (no count badge)
- toolbar: search field "Search documents", Sort icon button, grid/list toggle — idle
- shimmer: four skeleton cards mirroring the card anatomy (number badge, type badge, two-line title,
  category pill, file-name line, action row). Reduced motion stops the shimmer.

## Variant: content

- top_app_bar with count badge "6"
- toolbar: search, sort, grid/list toggle
- chip_row: "All 6" selected (filled `primary`), then Contrato 1, Autorización 1, Consulta 1,
  Financiero 1, Identidad y domicilio 1, Otros 1 — each a coloured dot plus its name
- grid of six `card`s, identical anatomy:
  1. number badge (`primary-container`) at the start, file-type badge at the end
  2. title, `title-medium`, two lines max
  3. category pill: dot + name
  4. original file name, small monospace `on-surface-variant`, one line, truncated from the START, then size
  5. action row: text buttons View (eye) and Download (download), More icon button at the end
  — no delete icon on any card; the grid leaves bottom room so the FAB never covers the last card
- Upload FAB: extended, bottom end, filled `primary`, upload icon + "Upload documents"; opens the upload form

## Variant: empty

- top_app_bar (no count badge); no toolbar, no chips, no FAB
- empty_state centred: folder icon in a `primary-container` circle, "No documents yet",
  "Documents added to this record will appear here." (centred)
- an outlined "Upload documents" tile, full width, below it: upload icon in a `primary-container`
  circle, "PDF, JPG or PNG"; opens the upload form

## Variant: error

- top_app_bar (no count badge); no toolbar, no chips
- error_state centred: alert icon in an `error-container` circle, "Couldn't load documents",
  one filled `primary` Retry button. Nothing else.

## Variant: offline

- top_app_bar with count badge "6"
- banner directly under it, `tertiary-container`, cloud-off icon: "You're offline, showing saved
  documents. Uploads and changes need a connection."
- toolbar and chip_row as in content
- the six cached cards; 01 and 18 carry a small "Saved" check pill and keep View / Download enabled,
  the others show View / Download disabled (muted). No FAB, no write actions.

## Interaction notes

- More menu: Edit details, Replace file, Delete (destructive tone) — offered whenever online; the
  server decides permission.
- Edit details opens a bottom sheet (name + description, full-width Save above Cancel).
- Delete opens a bottom sheet naming the document ("“Contrato de crédito firmado” will be removed…"),
  full-width red Delete above Cancel.
- Replace file and the Upload FAB / tile open the upload form; the list re-reads on return.
- A refused write shows a snackbar with the server's reason, e.g. "Couldn't delete Consulta buró: You
  don't have permission for this (HTTP 403)".
