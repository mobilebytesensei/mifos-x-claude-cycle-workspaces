<!--
generated_by: /idea-feature-export (loanApplication, fresh)
generated_at: 2026-12-19
feature_id: loanApplication
source: screens/loanApplication/api.yaml
-->

# Loan application (loanApplication) — API Contract

> Fineract field-officer gateway. Base `1.0/field/v1/`; basic auth; `Fineract-Platform-TenantId`
> header on every call. Reads are Store5-cached; create/modify/delete are offline-resilient writes.

| id | method | path | permission | valid states | description |
|---|---|---|---|---|---|
| get_loan_products | GET | `1.0/field/v1/loanproducts` | READ_LOAN | — | Loan products the officer can offer. |
| get_loan_template | GET | `1.0/field/v1/loans/template?clientId={c}&productId={p}&templateType=individual` | READ_LOAN | — | The (client, product) application template. |
| get_loan_datatables | GET | `1.0/field/v1/datatables?apptable=m_loan` | — | — | The m_loan datatables (columnHeaderData per column). |
| get_entity_datatable_checks | GET | `1.0/field/v1/entityDatatableChecks?offset=0&limit=-1` | — | — | Which m_loan datatables each product requires (product-scoped). |
| calculate_loan_schedule | POST | `1.0/field/v1/loans?command=calculateLoanSchedule` | — | — | Preview the repayment schedule (server-computed). Unavailable offline. |
| create_loan | POST | `1.0/field/v1/loans` | **CREATE_LOAN** | pre-submit | Submit the application → Submitted & pending. Queued offline (offlineWhenUnsent). |
| modify_loan | PUT | `1.0/field/v1/loans/{loanId}` | **UPDATE_LOAN** | submitted_pending | Modify a pending application (modifyApplication). Offline-queued write. Promotes LOAN·UPDATE backlog→implemented. |
| delete_loan | DELETE | `1.0/field/v1/loans/{loanId}` | **DELETE_LOAN** | submitted_pending | Delete a pending application (deleteApplication). Offline-queued delete command. Promotes LOAN·DELETE backlog→implemented. |

## Request bodies

- **calculate_loan_schedule / create_loan / modify_loan** share the loan payload: `clientId`, `productId`,
  `loanType: "individual"`, `principal`, term + repayment fields, interest/amortization fields,
  `transactionProcessingStrategyCode`, `loanPurposeId`, dates, `dateFormat`, `locale`, plus the
  `datatables[]` entries. `modify_loan` targets `{loanId}` of a Submitted-&-pending application.
- **delete_loan** takes no body; targets `{loanId}`.

## Permission gating

Every mutating call is gated in the UI by the Permission SoT (`Access.isAllowed(AppFeature.LOAN,
UserAction) × ProductScope.status(LOAN, action) × loan-status`). The feature never names a code —
`cmp-navigation` supplies a `GatedLink`. Under a maker-checker tenant, `UPDATE`/`DELETE` become pending
commands resolved by a checker (`*_LOAN_CHECKER` via `canCheck`).

## Offline

All GET reads are Store5-cached (NETWORK_WITH_CACHE, Room SoT). `create_loan` / `modify_loan` /
`delete_loan` are offline-resilient writes (MutationGateway / `offlineWhenUnsent`): offline they are
queued to the outbox and sent on reconnect. `calculate_loan_schedule` is the only strictly-online call.
