# Permission-driven release plan — the whole app, released role by role

**Date:** 2026-12-06 · **Status:** planned (tickets created, board aligned, versions dated) · **Target:** field officer by 31 Dec 2026 in Mifos X; whole app by 30 Apr 2027 · **Next step:** Release 1 designs in Google Stitch (MIFOSAC-803 → MIFOSAC-830)

## Summary

| | |
|---|---|
| **Goal** | The field officer app (Release 1) is complete by **31 Dec 2026** and ships as part of Mifos X |
| **Scope of Release 1** | 93 permissions (44 built, 6 planned, 43 to build), every screen redesigned on the new design system, 74 open tickets |
| **Effort** | 373 hours in December (335 + 16 design detail + 22 app lock, 7 Dec): about 131 lead (design moves to the lead) + about 242 contributors; the lead's 138 hours leave only 7 for reviews, so reviews must be shared |
| **After 1.0** | One release a month: supervisor (Jan), cash (Feb), servicing (Mar), shares and surveys (Apr 2027); whole app (396 permissions) complete 30 Apr 2027 |
| **Tracking** | Jira MIFOSAC: epics 824–828, versions *Field Operations 1.0–1.4*, week labels `fo-1.0-w1…w4` |
| **Design** | Stitch project *Mifos Field Operations App*: [https://stitch.google.com/projects/7827654798820675169](https://stitch.google.com/projects/7827654798820675169) |
| **Next step** | Direction chosen 7 Dec. Screen design one feature at a time: MIFOSAC-857…876 ([plan](PLAN-r1-screen-design-261207-001.md)), starting with onboarding |

The app is planned from Fineract's permissions, not from the existing screens. Every permission the
field app is responsible for becomes a screen or an action, and the app is released one role at a time.
**Release 1 is the field officer.** Every screen is designed fresh in Google Stitch on the new design system
(MIFOSAC-796) and built against the live API. The existing screens are not the reference.

Existing tickets → release stories: [`existing-ticket-release-map.tsv`](existing-ticket-release-map.tsv) (57 rows). Roadmap versions: Field Operations 1.0 … 1.4 (see *Roadmap*).

Full code-by-code map: [`permission-release-map.tsv`](permission-release-map.tsv) (396 rows: story, Jira key, release, status, feature, action, code, note, field-officer role).

## Where the numbers come from

| Source | What it gives |
|---|---|
| `source/…/core/model/permission-catalogue/SCOPE.md` (+ `scope.tsv`) | All 741 Fineract permission codes, each marked implemented / planned / backlog / not in this app (MIFOSAC-793) |
| `GET /roles/{id}/permissions` on mifos-bank-2 (15 real roles) | Which role holds which code. Role 12 (field officer, 149 codes incl. checker twins) defines Release 1 |
| `GET /permissions` on mifos-bank-2 | Current server catalogue: 1,082 codes (1,468 with `_CHECKER` twins). It is newer than the snapshot (adds teller, investment and ANPA modules, all back-office) |

## Scope

| Bucket | Codes |
|---|---:|
| Field app (this plan) | **396** |
| Web back office (not in this app — products, accounting, users and roles, configuration, jobs…) | 340 |
| Special grants (`ALL_FUNCTIONS`, `ALL_FUNCTIONS_READ`, `CHECKER_SUPER_USER`, `REPORTING_SUPER_USER`, `BYPASS_TWOFACTOR`) | 5 |
| **Total** | **741** |

## Releases

| Release | Role (reference roles on mifos-bank-2) | Epic | Codes | Built | Planned | To build |
|---|---|---|---:|---:|---:|---:|
| **R1** | **Field officer** (OFICIAL DE CAMPO) | [MIFOSAC-824](https://mifosforge.jira.com/browse/MIFOSAC-824) | **93** | 44 | 6 | 43 |
| R2 | Supervisor and approvals (SUPERVISOR, OFICIAL DE CONTROL, EJECUTIVO) | [MIFOSAC-825](https://mifosforge.jira.com/browse/MIFOSAC-825) | 104 | 23 | 3 | 78 |
| R3 | Cash, disbursal and transfers (TESORERO, CAJERO) | [MIFOSAC-826](https://mifosforge.jira.com/browse/MIFOSAC-826) | 26 | 3 | 2 | 21 |
| R4 | Loan servicing and recovery (REVISOR DE PRESTAMOS) | [MIFOSAC-827](https://mifosforge.jira.com/browse/MIFOSAC-827) | 30 | 4 | 8 | 18 |
| R5 | Shares, working capital and surveys | [MIFOSAC-828](https://mifosforge.jira.com/browse/MIFOSAC-828) | 62 | 2 | 0 | 60 |
| Reports | Each report gated on its own `READ_<report>`, so it serves every role (story in R1) | [MIFOSAC-839](https://mifosforge.jira.com/browse/MIFOSAC-839) | 81 | 81 | 0 | 0 |
| | | | **396** | 157 | 19 | 220 |

How codes were assigned:
1. Codes the field-officer role holds, plus field collections, went to R1.
2. Codes held by supervisor, control or branch roles went to R2.
3. Codes held by treasurer or cashier went to R3.
4. The rest were sorted by kind: approvals, lifecycle and deletes to R2; money movement to R3; end-of-loan and corrections to R4; shares, working capital and surveys to R5.

## Release 1: the field officer role

The reference field-officer role is **maker-only**. It creates and updates clients, loans, savings, guarantors and
collateral, and reads everything. It holds **no approve, disburse or activate**; those actions escalate to R2 and R3.
The app never shows a control for an action the user can't perform (MIFOSAC-792). Instead, each record shows its
state and who acts next (MIFOSAC-840).

Field work also needs collections, so Release 1 **adds 20 codes to the role definition** (MIFOSAC-829). They
are not held by the reference role today:

`REPAYMENT_LOAN` · `READ_COLLECTIONSHEET` · `SAVE_COLLECTIONSHEET` · `UPDATE_COLLECTIONSHEET` ·
`SAVECOLLECTIONSHEET_GROUP` · `SAVECOLLECTIONSHEET_CENTER` · `SAVEORUPDATEATTENDANCE_MEETING` ·
`DEPOSIT_SAVINGSACCOUNT` · `PAY_CLIENTCHARGE` · `READ_CALENDAR` · `CREATE_CLIENTIMAGE` · `UPDATE_CLIENTIMAGE` ·
`READ_DATATABLE` · `CREATE_GROUPNOTE` · `READ_GROUPNOTE` · `UPDATE_GROUPNOTE` · `CREATE_LOANNOTE` ·
`CREATE_SAVINGSTRANSACTIONNOTE` · `READ_SAVINGSTRANSACTIONNOTE` · `UPDATE_SAVINGSTRANSACTIONNOTE`

The role ships as an importable grant file, and a field-officer demo user with exactly this grant is set up on mifos-bank-1.

The reference role also holds some product-configuration codes (fixed/recurring deposit product, interest-rate chart,
payment type, product mix). Those stay in the back office and get no field-app screens.

## Tickets

Created 2026-12-06 in MIFOSAC.
- **Release 1 labels:** `fo-1.0`, `m1`, `permission-map`, `release-1-field-officer`. The design story carries `m2` and `design` instead of `m1`.
- **Later releases:** `permission-map`, `release-N`.
- **Columns:** each story carries its exact permission table in Jira. Codes = permissions in the story; Built and Planned are subsets.

| Release | Story | Summary | Codes | Built | Planned |
|---|---|---|---:|---:|---:|
| R1 | [MIFOSAC-829](https://mifosforge.jira.com/browse/MIFOSAC-829) | Field officer role: the 93 permissions, the 20 to add to the role, and a demo login | 93 | 44 | 6 |
| R1 | [MIFOSAC-830](https://mifosforge.jira.com/browse/MIFOSAC-830) | Design every Release 1 screen in Google Stitch (field officer) | — | — | — |
| R1 | [MIFOSAC-831](https://mifosforge.jira.com/browse/MIFOSAC-831) | Home, My day and app shell for the field officer | 1 | 1 | 0 |
| R1 | [MIFOSAC-832](https://mifosforge.jira.com/browse/MIFOSAC-832) | Clients: list, profile, create, edit, close and reactivate | 19 | 11 | 0 |
| R1 | [MIFOSAC-833](https://mifosforge.jira.com/browse/MIFOSAC-833) | Groups and centres: browse, profiles, members and group notes | 5 | 5 | 0 |
| R1 | [MIFOSAC-834](https://mifosforge.jira.com/browse/MIFOSAC-834) | Loan origination: application, collateral, guarantors and disbursement details | 14 | 4 | 2 |
| R1 | [MIFOSAC-835](https://mifosforge.jira.com/browse/MIFOSAC-835) | Loan account and field servicing: schedule, transactions, repayment, re-age, re-amortize | 13 | 5 | 4 |
| R1 | [MIFOSAC-836](https://mifosforge.jira.com/browse/MIFOSAC-836) | Savings and deposits: open accounts, deposit, account view and savings officer | 24 | 9 | 0 |
| R1 | [MIFOSAC-837](https://mifosforge.jira.com/browse/MIFOSAC-837) | Collection sheet, meetings and attendance — offline first | 11 | 3 | 0 |
| R1 | [MIFOSAC-838](https://mifosforge.jira.com/browse/MIFOSAC-838) | Notes and documents with camera capture | 6 | 6 | 0 |
| R1 | [MIFOSAC-839](https://mifosforge.jira.com/browse/MIFOSAC-839) | Reports: run the reports the user holds, offline results | 81 | 81 | 0 |
| R1 | [MIFOSAC-840](https://mifosforge.jira.com/browse/MIFOSAC-840) | What the field officer cannot do: "Waiting for approval" and who acts next | — | — | — |
| R2 | [MIFOSAC-841](https://mifosforge.jira.com/browse/MIFOSAC-841) | Client lifecycle for supervisors: activate, reject, withdraw, transfer, staff, delete | 24 | 11 | 0 |
| R2 | [MIFOSAC-842](https://mifosforge.jira.com/browse/MIFOSAC-842) | Groups and centres administration: create, activate, members, roles, staff, close | 25 | 5 | 0 |
| R2 | [MIFOSAC-843](https://mifosforge.jira.com/browse/MIFOSAC-843) | Loan approval: approve, reject, undo, withdraw, approved amount, loan officer | 26 | 3 | 2 |
| R2 | [MIFOSAC-844](https://mifosforge.jira.com/browse/MIFOSAC-844) | Savings approval and activation: savings, fixed, recurring and group savings | 29 | 4 | 1 |
| R2 | [MIFOSAC-845](https://mifosforge.jira.com/browse/MIFOSAC-845) | Checker inbox: approve or reject pending maker-checker commands | — | — | — |
| R3 | [MIFOSAC-846](https://mifosforge.jira.com/browse/MIFOSAC-846) | Disbursal: loans and GLIM, to savings, with down payment, undo | 8 | 1 | 1 |
| R3 | [MIFOSAC-847](https://mifosforge.jira.com/browse/MIFOSAC-847) | Deposits and withdrawals: savings, fixed and recurring deposits | 6 | 1 | 0 |
| R3 | [MIFOSAC-848](https://mifosforge.jira.com/browse/MIFOSAC-848) | Charges: pay and waive client, loan and savings charges; undo a waiver | 6 | 0 | 0 |
| R3 | [MIFOSAC-849](https://mifosforge.jira.com/browse/MIFOSAC-849) | Account transfers and standing instructions | 6 | 1 | 1 |
| R4 | [MIFOSAC-850](https://mifosforge.jira.com/browse/MIFOSAC-850) | Loan rescheduling: request, approve, reject | 4 | 4 | 0 |
| R4 | [MIFOSAC-851](https://mifosforge.jira.com/browse/MIFOSAC-851) | Close, foreclose, terminate, write off, charge off and sell a loan | 8 | 0 | 6 |
| R4 | [MIFOSAC-852](https://mifosforge.jira.com/browse/MIFOSAC-852) | Refunds, recovery payments, interest waivers and bounced cheques | 5 | 0 | 2 |
| R4 | [MIFOSAC-853](https://mifosforge.jira.com/browse/MIFOSAC-853) | Corrections: undo and reverse transactions, premature close, deposit amount | 13 | 0 | 0 |
| R5 | [MIFOSAC-854](https://mifosforge.jira.com/browse/MIFOSAC-854) | Share accounts: apply, approve, activate, additional shares, redeem, close | 16 | 2 | 0 |
| R5 | [MIFOSAC-855](https://mifosforge.jira.com/browse/MIFOSAC-855) | Working-capital loans with breach and delinquency actions | 41 | 0 | 0 |
| R5 | [MIFOSAC-856](https://mifosforge.jira.com/browse/MIFOSAC-856) | Surveys and scorecards in the field | 5 | 0 | 0 |

Links: MIFOSAC-803 (design direction) and MIFOSAC-829 (role) block MIFOSAC-830 (designs). MIFOSAC-830 blocks
every R1 build story (831–840). Each build story is *Related* to the existing redesign story for the same screens
(MIFOSAC-811…823 under MIFOSAC-802), which stays the record of the screen group being rebuilt. MIFOSAC-824 is related to MIFOSAC-802.

## Roadmap: versions and dates

**Goal: the field officer release (Release 1) is complete by 31 December 2026 and ships as part of Mifos X.**
The rest of the app follows at one release a month, so the whole app is complete by 30 April 2027. This replaces
the earlier Q2 2027 target for 1.0 and the M0–M3 milestones; their `m0`…`m3` labels were removed.

Each release is a Jira fix version with dates. Jira doesn't allow Start date or Due date on MIFOSAC epics (they
aren't on the edit screen), so the dates are on the versions.

| Version | Scope | Start | Release |
|---|---|---|---|
| **Field Operations 1.0** | **R1 field officer (MIFOSAC-824)**, the design system it needs, the R1 redesign stories, the Powered-by-Mifos mark, the two HIGH security fixes, App Store submission | 2026-12-01 | **2026-12-31** |
| Field Operations 1.1 | R2 supervisor and approvals (825), the rest of security and biometrics, sunlight mode (806), CI build time, docs, R2 redesign (815) | 2027-01-04 | 2027-01-29 |
| Field Operations 1.2 | R3 cash, disbursal and transfers (826), partner rebrand and guide (808, 810), charges and data tables redesign (821) | 2027-02-01 | 2027-02-26 |
| Field Operations 1.3 | R4 loan servicing and recovery (827) | 2027-03-01 | 2027-03-31 |
| Field Operations 1.4 | R5 shares, working capital and surveys (828): whole app complete | 2027-04-01 | 2027-04-30 |

Labels: 1.0 work carries `fo-1.0` and one week label below. Work after 1.0 carries `post-1.0` + `fo-1.1`…`fo-1.4`
(+ `release-N` where it maps to a permission story). Search `fixVersion = "Field Operations 1.0"` for the December scope.

### December: Release 1, week by week

| Week | Label | Dates | Work |
|---|---|---|---|
| 1 | `fo-1.0-w1` | 7–13 Dec | Pick the design direction (803), DESIGN.md and tokens (804), spec the R1 screens (807), role grant and demo login (829, 780), start the R1 Stitch designs (830) with sign-in and shell (811, 812) |
| 2 | `fo-1.0-w2` | 14–20 Dec | Component library (805), R1 designs finished, build **home and shell (831), clients (832), groups and centres (833)** with their redesigns (813, 814, 816) and fixes (787, 350); Powered-by-Mifos mark (809), app icon (441), theme fixes (625, 764, 138, 756) |
| 3 | `fo-1.0-w3` | 21–27 Dec | Build **loan origination (834), loan account and servicing (835), savings (836), collection sheet offline-first (837)** with redesigns 817–820 and the 30 mapped loan and collection tickets; HIGH security fixes (718 passcode hashing, 719 certificate pinning) |
| 4 | `fo-1.0-w4` | 28–31 Dec | Build **notes and documents (838), reports (839), "Waiting for approval" (840)** with redesigns 822, 823 and the mapped report tickets; device verification with the field-officer login; App Store submission (601), roadmap doc (353), offline translation fix (772); release into Mifos X |

Counts on 6 Dec: 74 open tickets in December (w1 8, w2 15, w3 36, w4 15), 88 items in Field Operations 1.0
including epics and stories; 1.1 has 31, 1.2 has 16, 1.3 has 14, 1.4 has 5.

### Effort and capacity (December)

Estimates are in hours of focused engineering work. They are sized from what each story already has: built and
planned codes from the permission map, plus the open tickets mapped to it. The screen redesign stories (811–823)
are inside the build estimates, because each screen is rebuilt once, on the new design system.

| Week | Ticket | Work | Area | Hours | Owner |
|---|---|---|---|---:|---|
| 1 | MIFOSAC-803 | Three design directions in Stitch on five anchor screens; pick one | Design | 6 | Lead |
| 1 | MIFOSAC-804 | DESIGN.md and design tokens from the chosen direction | Design | 8 | Lead |
| 1 | MIFOSAC-807 | Specify the Release 1 screens in the idea layer | Design | 12 | Lead |
| 1 | MIFOSAC-829 | Field officer role grant (93 + 20 codes) and demo login; includes 780 | Foundation | 4 | Lead |
| 1–2 | MIFOSAC-830 | Every Release 1 screen designed in Stitch and reviewed | Design | 20 | Lead |
| 2 | MIFOSAC-805 | Component library rebuilt on the new tokens | Design | 24 | Lead |
| 2 | MIFOSAC-831 | Home, My day and app shell (811, 812) | Build | 16 | Contributors |
| 2 | MIFOSAC-832 | Clients: list, profile, create, edit, close, reactivate (813, 814, 787) | Build | 24 | Contributors |
| 2 | MIFOSAC-833 | Groups and centres (816, 350) | Build | 10 | Contributors |
| 2 | MIFOSAC-809, 441 | Powered-by-Mifos mark, app icon | Brand | 6 | Contributors |
| 2 | MIFOSAC-625, 764, 138, 756 | Theme and form fixes | Design | 6 | Contributors |
| 3 | MIFOSAC-834 | Loan origination (817; 379, 386, 669, 685, 706) | Build | 28 | Contributors |
| 3 | MIFOSAC-835 | Loan account and servicing (818; 12 mapped tickets) | Build | 32 | Contributors |
| 3 | MIFOSAC-836 | Savings and deposits (819) | Build | 28 | Contributors |
| 3 | MIFOSAC-837 | Collection sheet, meetings and attendance, offline first (820; 9 mapped tickets) | Build | 32 | Contributors |
| 3 | MIFOSAC-718, 719 | Passcode hashing (Argon2), certificate pinning | Security | 16 | Contributors |
| 4 | MIFOSAC-838 | Notes and documents with camera (822; 92, 369) | Build | 10 | Contributors |
| 4 | MIFOSAC-839 | Reports with offline results (823; 5 mapped tickets) | Build | 10 | Contributors |
| 4 | MIFOSAC-840 | "Waiting for approval" and who acts next | Build | 8 | Lead |
| 4 | — | Device verification with the field officer login, regression tests | Quality | 16 | Lead |
| 4 | MIFOSAC-601 | App Store submission | Release | 8 | Lead |
| 4 | — | Mifos X release: build, release notes, store listings | Release | 6 | Lead |
| 4 | MIFOSAC-353, 772 | Product roadmap page, offline translation fix | Docs, fix | 5 | Lead / contributors |
| | | **Total** | | **335** | |

| Week | Dates | Hours |
|---|---|---:|
| 1 | 7–13 Dec | 50 |
| 2 | 14–20 Dec | 86 |
| 3 | 21–27 Dec | 136 |
| 4 | 28–31 Dec | 63 |
| | **December** | **335** |

| Area | Hours |
|---|---:|
| Build (10 feature stories) | 198 |
| Design system and designs | 76 |
| Security | 16 |
| Quality and device verification | 16 |
| Release, brand, docs, fixes | 29 |

**Capacity.**
- **The lead's 138 hours** cover the critical path: design direction, tokens, specs, Stitch designs, component
  library, role grant, "Waiting for approval", device verification and the release. That's about 115 hours, and the
  rest goes to reviewing every pull request.
- **Contributors carry about 220 hours** on the feature stories, security and brand. Most of the loan, collection and
  report work already has an owner on an open ticket (mapped above), so week 3 is mainly finishing in-flight work on
  the new design.
- **Week 3 runs in parallel by domain.** Loans, savings and the collection sheet are separate modules, so they don't
  block each other.

Hours are tracked in this plan and on each Jira story (an *Estimate* line in the description). The project's edit
screen has no time-tracking field.

**Risks to the 31 Dec date.**
- Week 3 is the heaviest week. Loans and savings hold most of the 43 R1 codes still to build.
- The design direction (803) is the critical path. Everything waits on it, and Stitch generation needs credits: the browser
  account has used its daily limit, so the API account takes over.
- The last week runs over the holidays.

If the date slips, the fallback is to cut reports polish (839) and the "Waiting for approval" screens (840) to
1.1, not the field actions.

## How the board fits together

There are two ways to view the same work, and they don't conflict:

- **Domain epics** (the `fo-1.0` restructure): clients, loans, savings, collections, reports, offline, security,
  design system, redesign, rebrand, CI, docs, quality. They hold the existing community tickets.
- **Release epics** (MIFOSAC-824…828): one per role-based release, with one story per screen group and the exact
  permission codes in each story.

The rule for an existing ticket is:
1. It is mapped to the release story whose permission codes it needs, with a **Relates** link to that story and the
   labels `permission-map` + `release-N`.
2. **Release 1 work stays in its domain epic** (that epic is part of 1.0).
3. **Later-release work that hasn't started moves to that release's epic**, so the `fo-1.0` epics only hold 1.0
   work.
4. **Later-release work already in progress or in review stays where it is** and only gets the release label and
   version, so contributors' open work isn't moved. When it merges, the screen stays hidden until the user holds
   the permission.
5. Cross-cutting tickets (security, design system, redesign, rebrand, CI, docs, quality, offline translation) have
   no permission code. They stay in their epic under Field Operations 1.0.

### Existing tickets mapped to release stories (2026-12-06)

| Release story | Existing tickets |
|---|---|
| R1 · MIFOSAC-829 role | 780 |
| R1 · MIFOSAC-832 clients | 787 |
| R1 · MIFOSAC-833 groups and centres | 350 |
| R1 · MIFOSAC-834 loan origination | 379, 386, 669, 685, 706 |
| R1 · MIFOSAC-835 loan account and servicing | 643, 647, 652, 666, 673, 688, 689, 691, 692, 697, 700, 701 |
| R1 · MIFOSAC-837 collection sheet (offline first) | 348, 368, 382, 383, 384, 385, 453, 488, 767 |
| R1 · MIFOSAC-838 notes and documents | 92, 369 |
| R1 · MIFOSAC-839 reports | 67, 70, 371, 378, 684 |
| R2 · MIFOSAC-843 loan approval | 682 *(in review)*, 686 → moved, 709 → moved |
| R2 · MIFOSAC-844 savings approval | 361 *(in review)*, 757 → moved |
| R3 · MIFOSAC-846 disbursal | 349, 381, 763 → all moved |
| R3 · MIFOSAC-847 deposits and withdrawals | 346 → moved |
| R3 · MIFOSAC-848 charges | 373 → moved |
| R3 · MIFOSAC-849 transfers and standing instructions | 672 *(in progress)* |
| R4 · MIFOSAC-851 close, foreclose, write off, sell | 687 *(in review)*, 693 *(in progress)*, 695, 696, 698, 699 → moved |
| R4 · MIFOSAC-852 refunds, waivers, recovery | 678 *(in review)*, 679, 694 → moved |
| R5 · MIFOSAC-856 surveys and scorecards | 374 → moved |

Full list with status, old and new parent: [`existing-ticket-release-map.tsv`](existing-ticket-release-map.tsv). Each moved ticket has a comment saying why; MIFOSAC-824 has the board summary.

Totals: 57 tickets mapped (36 R1, 21 later). 15 later-release tickets moved from the `fo-1.0` domain epics to
MIFOSAC-825…828, and 6 in-flight ones stayed put. The other 44 open tickets in the domain epics are cross-cutting
and stay with Field Operations 1.0, except the ones moved to 1.1 and 1.2 when the December goal was set (see *Roadmap*).

## What's next

**This week (7–13 Dec), in order:**
1. **Generate the three design directions (MIFOSAC-803)**: five anchor screens each in Stitch, then the lead picks
   one. Nothing else in December can start before this.
2. **DESIGN.md and tokens (MIFOSAC-804)** from the chosen direction.
3. **Field officer role (MIFOSAC-829)**: import the 113-code grant on the demo server and create the field officer
   demo login every screen is tested with.
4. **Release 1 screen specs (MIFOSAC-807)** in the idea layer, then the **Stitch designs (MIFOSAC-830)**: sign-in
   and shell first, then clients, so week 2's builds can start.
5. **Assign contributors** to 831–839 at the week-1 stand-up, so each build story has an owner before its week.

**Then:** weeks 2–4 as above, and the release into Mifos X on 31 Dec.

**After December:** 1.1 starts on 4 Jan 2027 with Release 2 (supervisor and approvals) and its own Stitch designs.
Releases 3–5 follow in February, March and April.

## Order of work

0. **Deadline:** all of steps 1–5 by 31 Dec 2026 (see the week plan above).
1. **MIFOSAC-803**: three design directions in Stitch on five anchor screens; the user picks one.
2. **MIFOSAC-804 / 805**: DESIGN.md, tokens and the component library from the chosen direction.
3. **MIFOSAC-829**: role grant and demo login (can run in parallel with 1–2).
4. **MIFOSAC-830**: every Release 1 screen designed in Stitch, reviewed screen by screen.
5. **MIFOSAC-831 … 840**: build per domain, device-verified with the field-officer login.
6. Releases 2–5, one a month from January to April 2027. Each starts with its own Stitch designs on the same system.

## Keeping it current

When a feature ships, its rows leave `scope.tsv` and `SCOPE.md` is regenerated (see the catalogue README).
Regenerate this plan's map from `SCOPE.md` + the role grants rather than editing it by hand.
