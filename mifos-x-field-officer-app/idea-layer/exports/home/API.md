<!--
generated_by: /idea-feature-export
generated_at: 2026-12-08
feature_id: home
generated_from_contract_version: "2.0.0"
sources:
  - screens/home/api.yaml
  - screens/home/data-flow.yaml
-->

# API — Home

All calls go over the existing authenticated Ktor client (Basic auth + tenant from the live instance) and are read
through Store5 `NETWORK_WITH_CACHE` streams — every module shows its cached data when offline (the sync icon turns
amber; no banner). A module whose permission the user lacks is never subscribed, so its endpoints are never called.
Verified against the sandbox OpenAPI spec (Fineract 1.17.0-SNAPSHOT) and the gateway. D4 (MIFOSAC-860) adds
`getGroupsWithCalendar`, `getReportList` and `approveLoan`.

## Endpoints (13)

| id | Method · path | Permission | Used for |
|---|---|---|---|
| getBusinessDate | `GET businessdate/BUSINESS_DATE` | READ_BUSINESS_DATE | the date "today" means — never the device clock |
| getOwnUser | `GET users/{userId}` | own record | firstname, office, **staff link** (portfolio scope) |
| generateCollectionSheet | `POST collectionsheet?command=generateCollectionSheet` | READ_COLLECTIONSHEET | Next stop amount due + clients; day-line total (a read despite POST) |
| getCheckerTasks | `GET makercheckers` | any *_CHECKER / CHECKER_SUPER_USER | supervisor Needs your approval |
| getLoansByStatus | `GET loans?status=100\|200\|300&offset&limit=200&orderBy=id&sortOrder=DESC` | READ_LOAN | Needs attention (overdue, due today), Waiting for approval, PAR30 |
| getClientsByStatus | `GET clients?status=pending\|active&officeId&limit=1` | READ_CLIENT | pending activations; counts via `totalFilteredRecords` |
| getPendingReschedules | `GET rescheduleloans?command=pending` | READ_RESCHEDULELOAN | supervisor approvals |
| getCentersWithCalendar | `GET centers/{centerId}?associations=collectionMeetingCalendar` | READ_CENTER + READ_CALENDAR | meetings today → Next stop |
| getGroupsWithCalendar | `GET groups/{groupId}?associations=collectionMeetingCalendar` | READ_GROUP + READ_CALENDAR | meetings today for groups outside a centre |
| getCountsByScope | `GET groups \| centers` | READ_GROUP / READ_CENTER | groups and centres in scope |
| getSavingsAccounts | `GET savingsaccounts?offset&limit=200` | READ_SAVINGSACCOUNT | savings in scope |
| getReportList | `GET reports` | READ_REPORT | Your reports (pinned, ≤3; Works offline / Needs network) |
| approveLoan | `POST loans/{loanId}?command=approve` | APPROVE_LOAN | supervisor inline Approve (after a confirmation naming the loan) |

## Requests

`generateCollectionSheet`:

```json
{ "officeId": 1, "staffId": 1, "transactionDate": "06 December 2026",
  "dateFormat": "dd MMMM yyyy", "locale": "en" }
```

`staffId` only when the user is staff-linked.

`approveLoan`:

```json
{ "approvedOnDate": "06 December 2026", "dateFormat": "dd MMMM yyyy", "locale": "en" }
```

Client activation uses `POST clients/{id}?command=activate` (ACTIVATE_CLIENT); checker tasks
`POST makercheckers/{id}?command=approve`.

## Module → source (D4)

| Module | Source |
|---|---|
| Greeting day line | getBusinessDate + meetings today + collection sheet total due |
| Next stop | getCentersWithCalendar / getGroupsWithCalendar + generateCollectionSheet; distance from device location to the centre's saved pinpoint (hidden when unknown) |
| Needs attention | getLoansByStatus(300) own scope → overdue + due today; documents missing from local synced documents |
| Waiting for approval | getLoansByStatus(100) + getClientsByStatus(pending) submitted by this user |
| Recent clients | SearchRecord history (local) |
| Your reports | getReportList + local pin preference |
| Needs your approval | getCheckerTasks + getLoansByStatus(100) + getClientsByStatus(pending) in the supervisor's office, top 3 |
| Branch today | collection sheet totals (collected %), PAR30 from getLoansByStatus(300), staff with a meeting today |
| Sync icon / first sync / sync failed | local outbox + offline download job — no network call |

## Paging + scope

- `GET loans` has **no loanOfficerId filter**. Pages of 200 are walked until `totalFilteredRecords` is covered
  (cap 2,000 rows); "own" is filtered client-side.
- Counts use `limit=1` and read `totalFilteredRecords` only.
- Money is shown in the tenant currency and never summed across currencies.

## Not used

| Endpoint | Why |
|---|---|
| `runreports/*` (Portfolio at Risk, Active Loans – Summary, FieldAgentStats, Aging) | BadSqlGrammarException on the PostgreSQL sandbox — figures are computed from core APIs |
| `centers?meetingDate=` | does not filter |
| `userdetails` | OAuth deployments only — 404 on the gateway |

## Error mapping

| Error | Behaviour |
|---|---|
| NoNetwork | modules keep cached data, sync icon amber; nothing cached anywhere → `error` state (Retry, Recent clients stay) |
| ServerError | that module says so in one line with Retry |
| Forbidden | should never surface (gated modules are not subscribed) — treated as a module error |
| Unauthorized | the app's existing session-expiry path |
