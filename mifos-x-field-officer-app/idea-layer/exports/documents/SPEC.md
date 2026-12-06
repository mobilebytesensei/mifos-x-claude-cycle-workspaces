<!--
generated_by: /idea-feature-export-spec
generated_at: 2026-11-28
feature_id: documents
generated_from_feature_version: "1.1"
sources:
  - screens/documents/docs.yaml
  - screens/documents/ui.yaml
  - screens/documents/api.yaml
  - screens/documents/flow.yaml
  - screens/documents/data-flow.yaml
  - screens/documents/demo-data.yaml
  - screens/documents/tests.yaml
  - flows/documents.yaml
  - journeys/field-officer-reviews-loan-documents.yaml
  - design-system/design-tokens.yaml
  - REQUIREMENTS.md (FR-DOC-01..06)
design_tier_consumed: stitch          # RULE-UI-SOURCE-001 US9: all 5 states — mockups/documents/stitch/0{1..5}-documents-* (phone renders)
tracker: MIFOSAC-785 (list + per-document actions; one shared screen for every record)
-->

# SPEC — Documents

The documents attached to one Fineract record — **one shared screen for clients, loans, savings
accounts and groups** (MIFOSAC-785). The officer finds a document by a **readable title**, sees its
number, file type and category at a glance, views or downloads it, and edits, replaces or deletes it
from a **More** menu — never from an icon on the card. **Upload documents** (a FAB, or the empty-state
tile) opens the upload form. The server decides permission; a refused write shows the server's reason.

| | |
|---|---|
| Feature id | `documents` |
| Module | `feature/documents` (renamed from `feature/document` 2026-11-28 — redesigned in place, NOT forked; package `kpt.feature.documents`) |
| Route | `DocumentListRoute(entityType: String, entityId: Int)` |
| Opened from | Client profile › Documents, Loan profile › Documents (+ summary menu), Savings › Documents, Group › Documents |
| Entry point / bottom nav | no / no — pushed detail screen with a back arrow |
| Business logic | `crud` — `content_input_submit`, `NETWORK_WITH_CACHE` |
| Version | 1.1 (2026-11-28) |

## Decisions (docs.yaml)

| id | Decision |
|---|---|
| one-generic-screen | `feature/documents` is the single documents screen for every record type, clients included (feature/client's own list + add form removed). Behaviour comes from a `DocumentProfile` chosen by `entityType`; the default profile is the plain readable list. |
| loan-profile | `LoanDocumentProfile` supplies the category mapping, the `{ID}-{NN}-` number parser and the known-code title dictionary. |
| derived-not-stored | Title, number and category are derived at display time by pure functions; Fineract storage is unchanged. An upload is named with the same derived title. |
| download-writes-a-file | Download saves the bytes (FileKit; browser download on web) and reports the real outcome. Fixes `document-download-saves-nothing`. |
| upload-through-the-form | Upload and Replace open the upload form; an Upload FAB once the list has documents, the tile on the empty state. The list re-reads once on return. |
| sheets-not-dialogs | Edit details and the delete confirmation are bottom sheets. |
| server-decides-permission | Writes are offered online; the server enforces them and a refusal shows its reason (documents-only exception to NFR-PERM-01). |
| no-card-delete | Delete lives only in More, behind a confirmation that names the document. |
| view-sort-remembered | Grid/list and sort order persist on the device (`core/datastore`). |
| offline-saved-only | Offline: cached list; View/Download only for documents saved on the device (marked **Saved**); writes and the FAB unavailable. |

## Permission model — enforced by the server

| Action | Fineract permission | Without it |
|---|---|---|
| List / View / Download | `READ_DOCUMENT` | screen not reachable |
| Upload (form) | `CREATE_DOCUMENT` | form shows the server's reason |
| Edit details / Replace file | `UPDATE_DOCUMENT` | snackbar / form shows the server's reason |
| Delete | `DELETE_DOCUMENT` | snackbar "Couldn't delete {title}: {reason}" |

Reason = Fineract's `defaultUserMessage`; for the field gateway's bare 403 (no message) → "You don't have
permission for this (HTTP 403)"; any other status → "HTTP n".

## Generic engine + profiles

```
DocumentProfile (interface)
  title(document): String          // name if set, else derived from fileName
  titleForFileStem(stem): String   // the same title, used to NAME an upload
  number(document): String?        // "-NN-" prefix, null when absent
  category(document): Category?    // null on the default profile → no chips, no tag
  fileType(document): FileType     // PDF / JPG / PNG / … from extension or MIME

DefaultDocumentProfile             // clients, savings, groups, anything else
LoanDocumentProfile                // registered for entityType = "loans"
  categories: Contrato (FIRMA, CONTRATO, COMPROMISO) · Autorización (AUTORIZACION, CARTA)
              Consulta (CONSULTA, REPORTE) · Evaluación (RESULTADO, EVALUACION)
              Financiero (CARATULA, ESTADO_CUENTA) · Identidad y domicilio (COMPROBANTE, CONSTANCIA)
              Otros (anything else)
repairEncoding(text)               // Latin-1 mis-decode repair: "MIGRACIÃN" → "MIGRACIÓN"
```

Title derivation: strip the `{ID}-{NN}-` prefix and extension → underscores to spaces → sentence case →
accents kept → known codes from the profile dictionary. The ID prefix never appears in a title.

## Components (ui.yaml → testTag)

| Component | testTag | Notes |
|---|---|---|
| top_bar | `documents_top_bar` · back `documents_back` | title, subtitle = parent record (Loan 412, Client 3 …), count badge |
| offline_strip | `documents_offline` | offline only, directly under the bar |
| toolbar | `documents_toolbar` · `documents_search` · `documents_sort` · `documents_view_toggle` | |
| category_chips | `documents_categories` | hidden on the default profile |
| document_grid | `documents_grid` · card `documents_card` | 1 / 2 / 3–4 columns; bottom room for the FAB |
| card actions | `documents_view` · `documents_download` · `documents_more` | |
| More menu | `documents_edit` · `documents_replace` · `documents_delete` | offered online; server-enforced |
| upload_fab | `documents_upload_fab` | content state, online; opens the upload form |
| upload_tile | `documents_upload` | empty state, online; opens the upload form |
| empty_state | `documents_empty` | centred title + body |
| screen_error_retry | `documents_error` · `documents_retry` | |
| skeleton | `documents_skeleton` | loading |

## State Model

### DocumentListViewModel — `BaseViewModel<DocumentListState, DocumentListEvent, DocumentListAction>`

- **State:** `query`, `category`, `menuFor`, `busy`, `preview`, `pendingDelete`, `editing`,
  `refreshOnReturn`, `saved`, `notice: DocumentNotice(kind, subject, detail, httpStatus)`; the list is
  `documentList: ScreenState<List<DocumentItem>>`, plus `listPreferences` and `isOnline`.
- **Actions:** Search · Sort · ToggleView · FilterCategory · OpenMenu/CloseMenu · View/ClosePreview ·
  Download · RequestEdit/DismissEdit/SaveEdit · RequestDelete/DismissDelete/ConfirmDelete · OpenUpload ·
  Resumed · Refresh · DismissNotice · NavigateBack.
- **Events:** NavigateBack · OpenUpload(entityType, entityId, documentId?).
- Screen states: `loading` → `content` | `empty` | `error` | `offline`.

### DocumentUploadViewModel

Pick file → Name pre-fills with `titleForFileStem` (typed text kept) → description → Submit → POST (new)
or PUT (replace). Errors: Offline · Forbidden (403) · Failed — each shows the server's reason when it
sent one.

## API (api.yaml — Fineract, no new endpoint)

| id | Method | Path | Used by |
|---|---|---|---|
| list_documents | GET | `/{entityType}/{entityId}/documents` | list, retry, return from the form |
| download_attachment | GET | `/{entityType}/{entityId}/documents/{documentId}/attachment` | View, Download, Edit details |
| upload_document | POST (multipart) | `/{entityType}/{entityId}/documents` | upload form (new) |
| update_document | PUT (multipart) | `/{entityType}/{entityId}/documents/{documentId}` | Edit details, upload form (replace) |
| delete_document | DELETE | `/{entityType}/{entityId}/documents/{documentId}` | Delete |

## Navigation (flow.yaml + flows/documents.yaml)

- In: Client profile, Loan profile, Savings summary, Group detail → `DocumentListRoute`.
- Out: View → document preview · Upload FAB / tile → upload form (new) · More › Replace file → upload
  form (that document) · back → opener.
- Edit details and Delete happen in bottom sheets on this screen and refresh the list.

## Design (Stitch, consumed per state)

| State | Mockup |
|---|---|
| loading | `mockups/documents/stitch/01-documents-loading/` |
| content | `mockups/documents/stitch/02-documents-content/` |
| empty | `mockups/documents/stitch/03-documents-empty/` |
| error | `mockups/documents/stitch/04-documents-error/` |
| offline | `mockups/documents/stitch/05-documents-offline/` |

Phone-first; content capped near 1200dp on wide screens. Category colour always paired with its name.

## Testing

20 scenarios in `screens/documents/tests.yaml` covering every state and every action contract,
including server refusals and the one-screen-for-every-record case; journey
`field-officer-reviews-loan-documents`. Unit tests for every `DocumentProfile` function and the
refusal → reason mapping (Fineract message, gateway 403, other status).

## Known Gaps / Out of scope

- Category / numbering / checklist configuration in Fineract (codes, product datatables).
- The Expediente del crédito numbered-slot panel and the Antes de aprobar checklist.
- ZIP download of all documents.
- Loan header redesign.
- Client profile, loan profile, group detail and savings summary have no idea-layer docset yet (declared `external` in `flows/documents.yaml`).
