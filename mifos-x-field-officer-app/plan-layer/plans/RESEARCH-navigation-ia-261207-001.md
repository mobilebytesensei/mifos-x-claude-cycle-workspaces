# Navigation and main components: a permission-driven structure

**Date:** 2026-12-07 · **For:** MIFOSAC-803 (design direction), MIFOSAC-830 (Release 1 designs), MIFOSAC-840 · **Status:** approved 2026-12-07 (with the Create sheet change below)

## Problem

The app is now fully dynamic: what a user sees depends on their role's permissions (396 field-app codes). We don't
know in advance which sections a user will have. The design needs one fixed set of main sections and components,
with clear rules for what happens when a permission is missing. Two issues from the first dashboard variants:

1. The main sections were not consistent across variants (Clients / Centres / Groups / Reports came and went).
2. Offline status took too much space. It should be a small indicator with details on tap.

## What the data says

### The current app

- **Bottom bar:** Home · Clients · Centers · Groups (`ForkTabRegistry.tabs`). Each tab is hidden without its READ
  permission (`AppFlow.CLIENTS_TAB / CENTERS_TAB / GROUPS_TAB`).
- **Drawer extras (from the original app):** Collection sheet, Checker inbox, Run reports, Path tracker.
- **Search:** magnifier in the top bar.

Three of the four tabs are entity lists. The field officer's real work (collect, follow up overdue, submit for
approval) sits in the drawer.

### Real roles on the reference server (mifos-bank-2)

| Role | Clients | Groups | Centres | Collect / repay / deposit | Approve | Reports |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Field officer (OFICIAL DE CAMPO) | ✓ | ✓ | ✓ | — (added in R1) | — | per report |
| Promoter (PROMOTOR) | ✓ | ✓ | ✓ | — | — | — |
| Executive (EJECUTIVO) | ✓ | ✓ | ✓ | — | — | ✓ |
| Supervisor | ✓ | ✓ | ✓ | — | — | ✓ |
| Control officer | ✓ | ✓ | ✓ | — | — | ✓ |
| Treasurer (TESORERO) | ✓ | ✓ | ✓ | disburse | — | ✓ |
| Cashier (CAJERO) | ✓ | ✓ | ✓ | ✓ | — | ✓ |
| Loan reviewer (REVISOR DE PRÉSTAMOS) | ✓ | ✓ | **—** | ✓ | ✓ | — |

Conclusions:
- Every role reads clients, but **not every role reads centres** (the loan reviewer doesn't). A centre tab can't be
  part of the fixed structure.
- Field work (collect), approvals and reports **vary by role**. They need to be sections that appear when they apply.
- The permissions group into five areas of work, not 396 screens.

### Permission volume by area (field-app scope, 396 codes)

| Area | Codes | Main entities |
|---|---:|---|
| Accounts | ~170 | Loan 39, working capital 23, savings 16, recurring 15, fixed 14, shares 12, GSIM/GLIM 14, charges, notes, transfers |
| Clients and their records | ~60 | Client 21, identifiers, images, addresses, family, notes, documents, collateral |
| Groups and centres | ~33 | Group 15, centre 9, group notes, meetings, calendar |
| Field collection | ~10 | Collection sheet, meeting attendance, repayment, deposit |
| Reports | 81 | One `READ_<report>` each |
| Approvals | across all | `APPROVE_*`, `ACTIVATE_*`, `REJECT_*`, `*_CHECKER` |

Accounts are always reached **through a client, group or search**. No field role browses "all loans", so accounts
don't need their own section.

## Proposal

### 1. Five main sections, always in this order

| # | Section | What it holds | Shown when the user holds… |
|---|---|---|---|
| 1 | **Home** | The user's day: modules (below) | always |
| 2 | **Clients** | One directory with scope tabs **Clients · Groups · Centres**. Each tab appears only with its READ permission; with one scope, no tabs | any of `READ_CLIENT`, `READ_GROUP`, `READ_CENTER` |
| 3 | **Collect** | Today's meetings and collection sheets, repayments and deposits due | any of `READ_COLLECTIONSHEET`, `REPAYMENT_LOAN`, `DEPOSIT_SAVINGSACCOUNT` |
| 4 | **Inbox** | Items waiting for **my** action (approve, activate, disburse, checker) and items **I** submitted that wait for someone else | any `APPROVE_*` / `ACTIVATE_*` / `*_CHECKER`, **or** any create permission (then it shows "Submitted by me") |
| 5 | **Reports** | Only the reports the user can run, each marked offline-ready or needs network | any `READ_<report>` |

- The order never changes. A missing section is simply absent, and the rest keep their order, so muscle memory
  holds across roles.
- **Groups and centres live inside Clients**, as scopes of one directory, not as separate tabs. They are the way
  clients are organised for group lending (see *Groups and centres* below).
- **Settings, Offline & sync, Path tracking, Help and Sign out** are in the profile menu (avatar), for every user.

### 2. Navigation container: adapts to the count and the screen

| Visible sections | Phone | Tablet | Desktop / web |
|---|---|---|---|
| 1 (Home only) | No navigation bar | No rail | No drawer |
| 2–5 | Bottom navigation bar | Navigation rail | Navigation drawer |

At most 5 sections exist, so a phone bar never overflows and needs no "More".

### 3. Persistent components (every screen)

| Component | Behaviour | Gate |
|---|---|---|
| **Top bar** | Office name · search · sync indicator · avatar | always |
| **Global search** | One search across clients, groups, centres, loans and savings. Scope chips show only permitted types; results from cached data work offline. | any READ of a searchable entity; else hidden |
| **Sync indicator** | A small icon in the top bar, never a banner (see *Offline*) | always |
| **Create (+)** | One button on Home and Clients. Opens a **full-screen bottom sheet** with every create option the user holds, grouped: **People** (client, group, centre), **Accounts** (loan, savings, recurring deposit, fixed deposit, share), **Records** (note, document, collateral, guarantor). A group with nothing permitted is removed; options that need a client first open a client picker. | any create permission; else the button is not drawn |

### 4. Home modules

Home is a vertical stack of modules. Each has its own gate and **disappears entirely** without it. The stack reflows
with no gap, and on tablet it flows into two columns.

| Order | Module | Content | Gate |
|---|---|---|---|
| 1 | **Today** | Meetings (centre lending) or client visits (individual lending), with collected vs expected | Collect section visible |
| 2 | **Due & overdue** | Count and amount, opens the list | `READ_LOAN` |
| 3 | **Quick actions** | Only permitted actions; maximum 4 plus "All actions" | at least one permitted action |
| 4 | **Needs your action** | Top 3 inbox items to approve / activate | Inbox has approver items |
| 5 | **Submitted by you** | Your items waiting for approval, with who acts next | any create permission |
| 6 | **Pinned reports** | Up to 3 reports | Reports section visible |
| — | **Find a client** | Search shortcut with recent clients; shown when the user has no Today and no Due module | `READ_CLIENT` only users |

### 5. Rules when a permission is missing

1. **Hide, never disable.** No greyed-out buttons or locked icons for missing permissions. The control isn't drawn.
2. **No empty containers.** A section, module, tab or menu with nothing permitted is removed with its heading.
3. **No permission ≠ no data.** If the user has the permission but there's no data (no meetings today), show a short
   empty state in the module. Only a missing permission removes it.
4. **Maker-checker is a state, not a block.** If the user can create but someone else approves, the item shows
   "Waiting for approval · branch supervisor" (MIFOSAC-840). The approve button is never shown.
5. **Deep links respect permissions.** A link or notification to a screen the user can't open goes to Home with a
   short message, never to a broken screen.
6. **Permissions are cached offline** with the session, so the app looks the same with no network.

### 6. Offline: an indicator, with details on tap

| State | Indicator in the top bar |
|---|---|
| Online, all synced | Cloud with a check, muted |
| Changes waiting | Cloud with a small count badge (e.g. 3) |
| Syncing | Cloud with a moving arrow |
| Offline | Cloud with a slash, amber |
| Sync failed | Cloud with a red dot |

**Tap → "Sync & offline" bottom sheet:**
- status and last sync time
- the outbox: each change with queued / syncing / failed and Retry
- "Sync now"
- "Download today for offline", with the last download time

**In lists:** an item that isn't synced yet shows a tiny clock icon beside it. No outbox module and no banner on Home.
The only exception is a **failed sync**, which shows a one-line alert on Home until resolved.

### 7. Groups and centres

They come from group lending (Grameen / joint liability):
- A **group** is about five borrowers who guarantee each other's loans.
- A **centre** is several groups in one village who meet weekly.

The officer's day is those meetings, which is why collection sheets and attendance hang off centres and groups.

The app should not be organised around them, so:
- They are scopes inside **Clients**, shown only with permission.
- A centre appears as a **meeting** ("Rampur · Tue 10:00") in Today and Collect.
- An institution that does only individual lending has no groups or centres. Its users see no scope tabs, and
  "Today" lists client visits instead of meetings.

## Worked examples

| User | Navigation | Home modules |
|---|---|---|
| Field officer (R1) | Home · Clients (Clients/Groups/Centres) · Collect · Inbox · Reports | Today, Due & overdue, Quick actions, Submitted by you, Pinned reports |
| Supervisor (R2) | Home · Clients · Inbox · Reports | Due & overdue, Needs your action, Pinned reports |
| Loan reviewer | Home · Clients (Clients/Groups, no Centres) · Collect · Inbox | Due & overdue, Quick actions, Needs your action |
| Promoter | Home · Clients · Inbox | Quick actions (New client), Submitted by you |
| Report viewer | Home · Clients · Reports | Find a client, Pinned reports |

## Web app audit: mifos-bank-1 (7 Dec 2026)

**Setup:** the Mifos X web app at `mifos-bank-1.mifos.community`, signed in as `fieldofficer`, which has the role
OFICIAL DE CAMPO with 202 permission codes. The public `mifos`/`password` login is rejected on this tenant.
**Method:** each menu and main route was opened at 1440 px and 412 px. Visible content, API errors and toasts were
recorded, then compared with the user's permission list.

### What the field officer sees

| Area | What's there | Permission check |
|---|---|---|
| Top bar | Institution ▾ (Clients, Loans, Groups, Centers, Reports) · Reports ▾ (All, Clients, Loans, Savings, Funds, Accounting) · **Admin ▾** (Organization, System, Products, Templates) · search · language · notifications · dark mode · avatar | Admin is shown to a field officer |
| Left rail | Icons only, no labels: Dashboard, Navigation, Remittances, Keyboard shortcuts, Help | — |
| Home | "Welcome fieldofficer", a "Search Activity" field and the Mifos logo. No work for the day | — |
| Dashboard | "Global Financial Dashboard" with 5 tabs (Dashboard, Onboarding Board, Commercial panel, Operations, Origination), branch/product/date filters, 9 KPI cards, charts | Toast **"Not authorised to run report: ClientTrendsByMonth"** |
| System page | Manage Roles and Permissions, Jobs, Hooks, Audit Trails, Reports, Configurations… | holds **no** `READ_ROLE`, `READ_SCHEDULER`, `READ_AUDIT`, `READ_HOOK` |
| Checker Inbox & Tasks | Client Approval, Loan Approval, Loan Disbursal, Mass Rejection | holds **no** `APPROVE_LOAN`, `DISBURSE_LOAN`, `ACTIVATE_CLIENT` |
| Individual Collection Sheet | Branch / date / staff form | holds **no** `READ_COLLECTIONSHEET` or `REPAYMENT_LOAN` |
| Reports catalog | "88 available", each with Run | holds `READ_REPORT` but only **1** report code (`READ_GroupSummaryCounts`) |
| Clients / Groups / Centers | Tables (1,112 clients, 11 groups, 3 centres) with Import and Create | holds `CREATE_CLIENT/GROUP/CENTER` ✓ |
| Navigation page | Title only, empty | — |
| Phone width (412 px) | No horizontal scroll; the top menus collapse to a hamburger. Desktop table layout is not field-friendly | — |

### Findings

1. **Navigation isn't permission-driven.** Admin, System, the approval tasks and the collection sheet are shown to
   a user who can't use them. Problems surface only as errors after a click, or as toasts, like the dashboard's
   "Not authorised to run report". This is exactly what our rule 1, *hide, never disable*, prevents.
2. **The catalog shows what exists, not what's allowed.** "88 available" reports, of which this user can run one.
   Our Reports section lists only permitted reports.
3. **The dashboard is organisation-wide and doesn't add up.**
   - The KPIs don't match the data: Clients 14 against 1,112 in the list; a chart total of 373,236; "Amount
     collected −$71.6K"; women borrowers 288 > clients 14.
   - Amounts are shown in $ whatever the tenant's currency is.
   - It looks like sample data, and it says nothing about a field officer's day.
   - Our Home answers "what do I do today", scoped to the user.
4. **Home is empty for the field officer**: a welcome line and a logo. Our Home is the stack of work modules.
5. **Structure is entity-first and admin-shaped.**
   - Institution ▾ lists Clients, Loans, Groups, Centers side by side.
   - Field work (collection sheet) and approvals sit in other places (left rail, Navigation page, checker inbox).
   - This is the same pattern as the current mobile app. Our five sections put work first.
6. **Icon-only left rail.** Dashboard, Navigation and Remittances aren't recognisable without labels. Our rail and bar
   always show labels.
7. **What works and should carry over:** the global search in the top bar; Create shown only to users with the
   create permission; the clean client, group and centre tables with status and office; dark mode; language switch.

### Consequences for our design

The audit confirms the proposal above and adds four points:
- **Permission-filter every catalog** (reports, tasks, products), not only navigation.
- **Never run a query the user isn't allowed**, so no "Not authorised" toasts. Modules check permission before
  loading.
- **Home must never be empty.** A user with only read access still gets "Find a client" and recent clients.
- **Show amounts in the tenant's currency**, from the office/currency config, never a hardcoded symbol.

Screenshots: session scratchpad `webaudit/` (home, dashboard, menus, routes, phone width).

## Design direction (chosen 7 Dec 2026)

The screens follow this structure in the Stitch project *Mifos Field Operations App*: [https://stitch.google.com/projects/7827654798820675169](https://stitch.google.com/projects/7827654798820675169).
The reference screens are Home (field officer), Collect, All actions and Supervisor home, plus the approved onboarding set.

## Next step

Regenerate the dashboard variants with this structure fixed. The visual style varies; the sections, modules,
search and sync indicator stay the same. Show each variant for three users (field officer, supervisor, report
viewer) so the dynamic behaviour can be judged side by side.
