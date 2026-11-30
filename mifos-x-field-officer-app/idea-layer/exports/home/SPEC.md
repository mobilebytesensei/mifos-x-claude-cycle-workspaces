<!--
generated_by: /idea-feature-export-spec
generated_at: 2026-11-28
feature_id: home
generated_from_feature_version: "1.1"
sources:
  - screens/home/docs.yaml
  - screens/home/ui.yaml
  - screens/home/api.yaml
  - screens/home/flow.yaml
  - screens/home/data-flow.yaml
  - screens/home/tests.yaml
  - design-system/design-tokens.yaml
  - design-system/app-shell.yaml
  - REQUIREMENTS.md (FR-DASH-01..07, NFR-PERM-01)
design_tier_consumed: stitch          # RULE-UI-SOURCE-001 US9: all 5 states — mockups/home/stitch/0{1..5}-home-* (2026-11-28 redesign, phone renders)
-->

# SPEC — Home

The field officer's daily work surface and the Home tab. It answers "what needs me today": the day's
collections, the work queue, meetings due today, a portfolio summary, and quick actions. Every card and
action is driven by the signed-in user's Fineract permissions — **absent, never disabled**, when the
user lacks the right.

| | |
|---|---|
| Feature id | `home` |
| Module | `feature/home` (flat; pinned) |
| Route | `HomeRoute` (no params) — Home tab start destination |
| Entry point | yes — first tab after sign-in |
| Bottom nav | yes — Home · Clients · Centers · Groups (`app-shell.yaml`); navigation rail at medium/expanded |
| Business logic | `composite` — `read_dashboard`, `NETWORK_WITH_CACHE` |
| Version | 1.1 (2026-11-28 dashboard redesign) |

## Decisions (docs.yaml)

| id | decision |
|---|---|
| portfolio-scope | "My portfolio" when the user has a staff link (`GET /users/{id}.staff`); office-wide otherwise |
| own-loan-queues | approval/disbursal queues count only the officer's own loans (`loanOfficerId == staffId`, else `submittedByUsername == username`) |
| dashboard-is-home | the dashboard IS the Home tab; search stays on the top-bar magnifier |
| no-account-creates-on-home | quick actions: client · group · centre · collection sheet · run reports · search · path tracker — loan/savings/share/collateral start from the client profile |
| dashboard-redesign-2026-11-28 | restyle, same sections: one aligned top bar with the avatar menu; text-only greeting; one-row card headers; compact work-queue rows; one inline error per failed card; flat outlined cards; responsive |

## Permission model

`has(code) = code ∈ permissions || ALL_FUNCTIONS || (READ_* && ALL_FUNCTIONS_READ) || (*_CHECKER && CHECKER_SUPER_USER) || (READ_<report> && REPORTING_SUPER_USER)`.
Source: `POST /authentication → permissions[]`, persisted with the session. A card the user cannot read is
never subscribed and never rendered.

## App-Shell

| Element | Resolved for home |
|---|---|
| Top bar | visible, every state. `cmp-navigation` `DashboardTopBar` (`dashboard_top_bar`): ONE 64dp row, items vertically centred, hairline bottom divider — logo mark · "MifosXDroid" · connection pill (Online green / Offline amber) · Search `dashboard_search_action` · Notifications `dashboard_notification_action` (unread badge, hidden at 0) · profile avatar `home_profile` (hidden while loading). No settings gear in the bar. |
| Avatar menu | Profile → `profile` · Settings `home_settings` → `settings` |
| Bottom navigation | compact only; medium/expanded → navigation rail, same four destinations |
| FAB | none |
| Safe area | top + bottom respected |

## Screens

| Screen | ViewModel | States (ui.yaml) |
|---|---|---|
| `HomeDashboardScreen` (Home tab body, via `BackboneRegistry.homeBody`) | `HomeViewModel` | loading · content · partial_failure · error · offline |
| `LoanQueueScreen` (`LoanQueueRoute(status)`) | `LoanQueueViewModel` | loading · content · empty · error |

## Components (ui.yaml → testTag)

| Component | testTag | Permission | Contents |
|---|---|---|---|
| top_bar | `dashboard_top_bar` | — | see App-Shell; actions search · notifications · avatar menu |
| header | `home_header` | — | TEXT ONLY: greeting (morning/afternoon/evening) + office · business date · instance; scope chip `home_scope_chip`. No avatar, no settings icon, no buttons |
| card_skeletons | `home_skeleton` | — | per-card shimmer in the card's real shape (loading) |
| collections_card | `home_collections` | READ_COLLECTIONSHEET | header row: title + "Open collection sheet ›" `home_open_collection_sheet` on one baseline; 2-column KPI grid kept 2-column on phones |
| work_queue_card | `home_work_queue` | per row | header: title + amber "N pending" pill. Compact 56dp rows (tinted icon square · label · count chip · chevron): checker `home_queue_checker` (*_CHECKER) · approval `home_queue_approval` / disbursal `home_queue_disbursal` (READ_LOAN) · pending clients `home_queue_pending_clients` (READ_CLIENT) · reschedules `home_queue_reschedules` (READ_RESCHEDULELOAN) · drafts `home_queue_drafts` (local, hidden at 0). Zero count renders muted |
| meetings_card | `home_meetings` / row `home_meeting_row` | READ_CALENDAR + READ_CENTER | centres whose collection meeting falls on the business date |
| portfolio_card | `home_portfolio` | per tile | active clients · active loans · outstanding (full-width tile) · overdue · in arrears · PAR · savings · groups · centres — figures, **not tappable** |
| quick_actions | `home_quick_actions` / `home_qa_*` | per action | 7 tiles, 4 per row on phones: new client · new group · new centre · collection sheet · run reports · search · path tracker |
| card_error_retry | `home_card_error` | — | partial_failure: ONE inline row inside the failed card's body (icon · "Couldn't load this card" · Retry); retries that card only. Never a second banner, never a rewritten subtitle |
| screen_error_retry | `home_screen_error` | — | error: every remote card failed; one centred block with a single Retry-all |
| recent_card | `home_recent` | — | hidden — no recently-opened source exists yet (see Known Gaps) |

## State Model

### HomeViewModel — `BaseViewModel<HomeUiState, HomeEvent, HomeAction>`

```
HomeUiState(
  header: HomeHeader(name, initials, officeName, businessDate?, instanceName?, ownPortfolio),
  cards: List<HomeCardSlot(id: COLLECTIONS|WORK_QUEUE|MEETINGS|PORTFOLIO, state: ScreenState<HomeCard>)>,
  quickActions: List<QuickAction>,
  draftCount: Int,            // local, never a loading slot
)
HomeAction = Retry(card) | RetryAll | Refresh | OpenSearch | OpenNotifications | OpenProfile | OpenSettings
           | OpenCollectionSheet | OpenCheckerInbox | OpenLoans(status) | OpenPendingClients
           | OpenReschedules | OpenDrafts | OpenMeeting(meeting) | QuickAction(action) | OpenRecent(record)
HomeEvent  = Navigate*(...)   // one per destination in Navigation below
```

One `ScreenState` slot per card, each from its own repository stream — one slow or failed source never
blanks the others (FEATURE_LAYER "Dashboard fan-out shape"). Multi-source cards fuse with
`combineScreenStates`; scope-dependent cards use `combineContent`.

| State | Renders |
|---|---|
| loading | top bar (avatar hidden) + greeting from the session; every card a shimmer skeleton |
| content | all permitted cards with figures |
| partial_failure | failed cards show `card_error_retry` inline; the rest show content |
| error | top bar + greeting + `screen_error_retry` + quick actions + recent |
| offline | connection pill "Offline"; cards show cached figures with their age; drafts row live |

### LoanQueueViewModel

`state: StateFlow<ScreenState<List<DashboardLoan>>>` — the same "own" rule as the dashboard count, so the
list always matches the number tapped. Empty → "No loans in this queue".

## API

See `API.md`. Substrate: `kpt.core.data.dashboard.DashboardRepository` over five `@StoreProvider`
stores (`dashboardUser`, `dashboardBusinessDate`, `dashboardLoans`, `dashboardClientCount`,
`dashboardSavings`), plus the existing Checker inbox, Collection sheet, Center, Group, FormDraft and
ServerConfig repositories. The redesign adds no endpoint.

## Navigation (flow.yaml)

| Trigger | Target |
|---|---|
| Top-bar Search / Search tile | `search` |
| Top-bar Notifications | `notifications` |
| Avatar menu → Profile | `profile` |
| Avatar menu → Settings | `settings` |
| Open collection sheet / Collection sheet tile | `individualCollectionSheet` |
| Checker inbox tasks | `checkerInbox` |
| Loans awaiting approval / disbursal | `loanAccountList` → `LoanQueueRoute(100 \| 200)` → loan profile |
| Clients pending activation | `clientList` |
| Pending reschedule requests | `loanReschedules` (checker inbox reschedules tab) |
| My unsynced drafts | `syncAndDrafts` |
| Meeting row | `centerDetail` |
| New client / group / centre | `createNewClient` / `createGroup` / `createCenter` |
| Run reports | `runReports` |
| Path tracker | `pathTracker` |

## Design (Stitch, consumed per state — 2026-11-28 redesign)

Flat cards on `background` (#FAFAFB): 1dp `outlineVariant` hairline, 12dp radius, 16dp padding, 8dp gaps,
no heavy shadows. Every card header is one row — title start, text action end, same baseline. Work queue:
compact rows with tinted icon squares and tone-coded count chips (amber approvals, indigo disbursals,
emerald clients, neutral otherwise, muted at zero). Portfolio: 2-column figure tiles, outstanding spans
both columns; money via `MoneyText` (overdue `moneyNegative`, savings `moneyPositive`). Quick actions:
4-column grid, circular `primaryContainer` badges. Partial failure: one `errorContainer` inline row per
failed card. Error: one centred block (alert icon in an `errorContainer` circle, title, one line, full-width
Retry), quick actions + recent below. Responsive: compact single column (KPI grids stay 2-column);
medium/expanded two columns — (collections, work queue, meetings) | (portfolio, quick actions, recent) —
with a navigation rail; expanded content capped near 1200dp.

## Testing

`tests.yaml` — 25 scenarios (18 high · 6 medium · 1 low), incl. the redesign: `content_top_bar_single_row`,
`content_avatar_menu_opens_settings`, `content_tap_notifications`, `partial_failure_single_inline_error`.
Implemented today: `HomeViewModelTest`, `HomeDashboardScreenUiTest`. Maestro: `maestro/happy_path.yaml`.

## Known Gaps

| Gap | Why | Rendered as |
|---|---|---|
| Collected today / goal / progress hero; Overdue clients tile | `IndividualCollectionSheet` carries `totalDue` only — no collected amount, no overdue count | omitted; clients due + amount due shown (mockup figures are illustrative) |
| Meeting time + status | centre calendars give the date only | omitted; name + groups count |
| Group meetings | `GroupWithAssociations` twin has no meeting calendar | centres only |
| Recently opened | no recently-opened history source in the app | card hidden (`hidden_when: no recent records`) |
| Work queue "View all" | no declared destination in flow.yaml | omitted — a dead control otherwise |
| Clients pending activation filter | the client list has no status filter | opens the full client list |
| Header date names | app-wide dates are English-only (DateHelper) | "Mon 26 Oct 2026" in English |
