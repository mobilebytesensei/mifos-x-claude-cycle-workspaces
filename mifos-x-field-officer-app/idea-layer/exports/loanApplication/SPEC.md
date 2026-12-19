<!--
generated_by: /idea-feature-export (loanApplication, fresh)
generated_at: 2026-12-19
feature_id: loanApplication
generated_from_feature_version: "1.0"
generated_from_contract_version: "2.0.0"
supersedes: newloan
sources:
  - screens/loanApplication/docs.yaml
  - screens/loanApplication/ui.yaml
  - screens/loanApplication/api.yaml
  - screens/loanApplication/flow.yaml
  - screens/loanApplication/data-flow.yaml
  - screens/loanApplication/tests.yaml
design_tier_consumed: stitch            # 14 Stitch frames at mockups/loanApplication/stitch/ (RULE-UI-SOURCE-001 tier-1)
-->

# Loan application (loanApplication) — Implementation Specification

> **FRESH feature** — built from scratch, nothing carried from `newloan` (which it supersedes).
> **Source of Truth**: `idea-layer/screens/loanApplication/` · **Status**: enriched · design SoT = 14 Stitch frames at `mockups/loanApplication/stitch/{state}/code.html` (RULE-UI-SOURCE-001 tier-1).
> **Permission SoT**: `core/model/access/` — `Access` × `ProductScope` × loan-status, per action.

The individual loan-application **lifecycle** for a field officer, permission-driven end to end: a
pushed wizard that **creates** an application, and — after creation, while **Submitted & pending** —
lets a permitted officer **modify** or **delete** it, plus **resume** a local draft. Every read is
Store5-cached (offline-first); create/modify/delete are offline-queued writes.

| | |
|---|---|
| Module | `feature/loan` (`kpt.feature.loan.loanapplication`) |
| Classes | `LoanApplicationScreen` · `LoanApplicationViewModel` · `LoanApplicationRoute(clientId: Int, loanId: Int? = null)` |
| Shell | top app bar (back + "Loan application" + "Step X of N"); no bottom nav; no FAB |
| Layout | one commonMain wizard screen; `md:max-w-[720px]` centred column like Home |
| Design | 14 Stitch frames at `mockups/loanApplication/stitch/{state}/code.html` (tier-1 SoT, NOT `newloan`'s) |

## The permission model (the point of this feature)

Three gates — **ALL must pass** for an action to render/run. The feature **never names a permission
code**; `cmp-navigation` hands it a `GatedLink` (`FlowEntry → Access.isAllowed`):

1. `Access.isAllowed(AppFeature.LOAN, UserAction.X)` — the user holds the granted Fineract permission
   (maker-checker: `asChecker` / `canCheck` for `*_LOAN_CHECKER`).
2. `ProductScope.status(AppFeature.LOAN, UserAction.X)` — the app offers it (`IMPLEMENTED` / `PLANNED` / `BACKLOG` / `NOT_IN_APP`).
3. loan-status lifecycle — the business gate.

| Action | `UserAction` | code | ProductScope today → ship | Valid state | Where it surfaces |
|---|---|---|---|---|---|
| Create | CREATE | `CREATE_LOAN` | implemented | pre-submit → Submitted & pending | client → Loan Accounts → add new |
| Modify | UPDATE | `UPDATE_LOAN` | **backlog → implemented** | Submitted & pending only | loan-detail action menu (GatedLink) |
| Delete | DELETE | `DELETE_LOAN` | **backlog → implemented** | Submitted & pending only | loan-detail action menu (GatedLink) |
| Resume draft | — | — (local) | n/a | draft | Sync & Drafts / wizard draft banner |

Out of scope (stay where they are): Approve (`APPROVE_LOAN`, loan-detail), Reject/Withdraw (backlog).

**Product-scope promotion:** shipping Modify + Delete removes the `LOAN UPDATE` and `LOAN DELETE`
rows from `core/model/permission-catalogue/scope.tsv` (the generator derives *implemented* from code).

## State model (LoanApplicationViewModel)

- **Wizard (create/modify):** `clientId`, `loanId: Int?` (set when modifying), `step`, `template`,
  `schedule`, `numbers`/`selections`/`dates`/`toggles`, `datatables`/`datatableValues`/`datatableErrors`,
  `isLoadingTemplate`/`templateError`, `isLoadingSchedule`/`scheduleError`, `isSubmitting`, `result`.
- **Steps:** `Product → Terms → [one DatatableStep per required datatable, BEFORE Schedule] → Schedule → Review`.
- **Result (terminal, full-screen):** `Submitted` (created/modified, awaiting approval) · `SavedOffline` (queued).
- **Actions:** `OnProductSelected`, `OnFieldChanged`, `OnDatatableFieldChanged`, `OnNext/OnBack`,
  `OnChangeProduct` (open the picker sheet → reload `(client,newProduct)` template + datatables → rebuild steps),
  `OnConfirmProductSwitch(choice)` (`KeepCurrent` / `SaveDraftAndSwitch` / `SwitchAndClear`),
  `OnSubmit` (create ⟶ CREATE_LOAN, or modify ⟶ UPDATE_LOAN when `loanId != null`), `OnDeleteConfirmed`
  (⟶ DELETE_LOAN), `ResumeDraft`/`SaveAndExit`, retries.
- **DI:** `LoanRepository` (products/template streams, cached) + `LoanCommandRepository`
  (`calculateLoanSchedule`, `createLoanAccount`, **`modifyApplication`**, **`deleteApplication`** — the
  last two NEW), all writes via the mutation gateway with `offlineWhenUnsent`.

## Datatable step (dynamic, M3 per column type)

Each required datatable (from `entityDatatableChecks`, product-scoped) renders one step; each column →
the M3 component for its Fineract `columnDisplayType` (STRING/TEXT→text, INTEGER/DECIMAL→number,
DATE→date picker, CODELOOKUP/CODEVALUE→exposed dropdown, BOOLEAN→switch). Datatables come **before** Schedule.

## Product landing + change product (the builder entry)

- **Product is the landing** — the wizard's first screen is the searchable product picker. The officer
  chooses a product; the stepper is **built from it** (its required `entityDatatableChecks` datatables
  become steps). No stepper/steps are shown before a product is chosen.
- **Change product from any step** — a "Change product" affordance on the stepper (`OnChangeProduct`)
  opens the searchable picker as an **M3 modal bottom sheet** over the dimmed step. Picking a *different*
  product with details already entered raises a **dialog** (`OnConfirmProductSwitch`): **Keep current** ·
  **Save as draft & switch** (persist current entries to the `offlineWhenUnsent` draft, then switch) ·
  **Switch & clear** (discard product-specific entries). A switch reloads `get_loan_template` + datatables
  for the new product and **rebuilds the steps**.
- **On modify**, the product is **locked** (a pending application's product cannot change) — the
  "Change product" affordance is hidden.

## Presentation archetypes (RULE-SCREEN-PRESENTATION-001)

Each state declares its container in `ui.yaml#state_presentation`: **full-screen** for wizard steps
(product/terms/datatable/schedule/review/modify_entry) and results (submitted/saved_offline/deleted);
**modal bottom sheet** for the pickers (change_product, action_menu); **dialog** for the decision/
progress moments (change_product_confirm, delete_confirm, submitting). Codegen surfaces each screen in
its declared container.

## The post-creation action surface (ownership boundary)

- The create/modify **wizard** + the data path (`modifyApplication`/`deleteApplication`) are this feature's.
- The **Modify / Delete triggers** render on the **loan-detail (`LoanSummary`) action menu** for a
  Submitted-&-pending loan, as permission-gated `GatedLink`s — exactly like Approve today. `LoanSummary`
  gains two gated menu items; `loanApplication` provides the entries + the pre-filled wizard route.
- Maker-checker: under a maker-checker tenant, Modify/Delete become pending commands a checker resolves
  (`canCheck` / `*_CHECKER`) in the checker inbox — the triggers are unchanged.

## States & loaders

loading = screen-shaped shimmer (never a spinner) · error = calm tonal card + Retry (offline distinct) ·
submitting = branded Mifos overlay · submitted / saved_offline / deleted = full-screen results.

## Offline-first (Store5)

Reads cached (NETWORK_WITH_CACHE); create/modify/delete queue offline (offlineWhenUnsent) and sync.
Schedule preview needs the server; offline the officer still proceeds to Review + submit.

## Acceptance criteria

1. Create → CREATE_LOAN; Submitted & pending; gated by Access × ProductScope × loan-status.
2. Modify a pending application → UPDATE_LOAN (promotes LOAN·UPDATE backlog→implemented); pending-only; pre-filled wizard; offline-queued.
3. Delete a pending application → DELETE_LOAN (promotes LOAN·DELETE backlog→implemented); pending-only; offline-queued delete command.
4. Resume draft → local only; Submit reuses CREATE_LOAN.
5. Modify/Delete triggers render on the loan-detail as GatedLinks; the feature names no permission code.
6. Product is the landing; the stepper is built from the chosen product. Change-product from any step reloads the template + rebuilds steps; changing with entered data confirms (Keep / Save-draft / Clear); product is locked on modify.
7. Each state renders in its declared presentation container (full-screen / bottom-sheet / dialog, RULE-SCREEN-PRESENTATION-001).
8. Maker-checker aware; datatables before Schedule; responsive `md:max-w-[720px]`.
