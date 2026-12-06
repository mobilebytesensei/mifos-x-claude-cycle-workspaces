<!--
generated_by: /idea-feature-export
generated_at: 2026-11-28
feature_id: documents
sources:
  - screens/documents/api.yaml
  - screens/documents/data-flow.yaml
  - dtos/Document.yaml
  - dtos/DocumentUpload.yaml
-->

# API — Documents

All calls go over the existing authenticated Ktor client (Basic auth + tenant from the live instance)
through `core/network` `DocumentApi`. The list is read through a Store5 `NETWORK_WITH_CACHE` stream keyed
by `{entityType}:{entityId}`, so a list loaded once renders offline. **No new endpoint** — titles, numbers
and categories are derived on the client. `entityType` is `clients`, `loans`, `savings` or `groups`.

## Endpoints (5)

The **server** enforces the permission column: every write is offered online and a refusal is shown
with the server's reason (documents-only exception to NFR-PERM-01).

| id | Method · path | Enforced permission | Used for |
|---|---|---|---|
| list_documents | `GET {entityType}/{entityId}/documents` | READ_DOCUMENT | the list (+ Retry) → `List<Document>` |
| download_attachment | `GET {entityType}/{entityId}/documents/{documentId}/attachment` | READ_DOCUMENT | View (preview), Download (save) and Edit details (re-sent bytes) |
| upload_document | `POST {entityType}/{entityId}/documents` (multipart) | CREATE_DOCUMENT | the upload form, new document — one file per request |
| update_document | `PUT {entityType}/{entityId}/documents/{documentId}` (multipart) | UPDATE_DOCUMENT | Edit details (current bytes + new details) · the upload form in Replace mode |
| delete_document | `DELETE {entityType}/{entityId}/documents/{documentId}` | DELETE_DOCUMENT | Delete, after the confirmation sheet |

## DTOs

- `Document` (response) — `id, parentEntityType, parentEntityId, name?, fileName, size?, type?, description?`
- `DocumentUpload` (multipart request) — `name, description, file` (Fineract's PUT replaces the file too, so Edit details re-sends the current bytes)

## Error handling

| Case | Surface |
|---|---|
| list fails, nothing cached | screen error + Retry |
| offline with cache | offline banner; writes and the Upload FAB unavailable |
| attachment fetch / file write fails | snackbar "Couldn't download …" — never a false success |
| edit or delete refused | snackbar "Couldn't … {title}: {reason}" — Fineract's `defaultUserMessage`, else "You don't have permission for this (HTTP 403)" for the gateway's bare 403, else "HTTP n"; the document stays |
| upload refused | the upload form's error dialog with the same reason |

The HTTP status is read from the status the client states (`invalid: 403`), never from a 3-digit id in
the request URL (core-base `ErrorCategory` fix, 2026-11-28). Writes invalidate the list key; the list
also re-reads once when the officer returns from the upload form.
