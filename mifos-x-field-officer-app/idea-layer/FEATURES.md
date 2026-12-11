# Feature Registry — mifos-x-field-officer-app

> **Total**: 25 | **Designed**: 20 | **Implemented**: 20
> **Last Updated**: 2026-11-04

---

## Features

| # | Feature | Flow | Priority | Dependencies | Version | Designed | Impl | Status |
|:-:|---------|------|:--------:|-------------|:-------:|:--------:|:----:|--------|
| 1 | about | — | P0 | — | v1 | ✅ | ✅ | enhanced 2026-12-08 (white-label: product name/logo/organisation from app-profile + fixed "Powered by Mifos Initiative" — FR-BRAND-01..03) · enrich_staleness: stale |
| 2 | activate | — | P0 | — | v1 | ✅ | ✅ | — |
| 3 | auth | — | P0 | — | v1 | ✅ | ✅ | enhanced 2026-12-08 (D2 redesign MIFOSAC-858 — screens/signin: branding, Server link, failure and offline-passcode states, first sign-in → Get ready for offline → app lock — FR-SIGN-01..04; D2a MIFOSAC-877 — screens/serverConfig: demo instances + your own servers, Test connection, Try as role, safe switching — FR-SRV-01..07) · enhanced 2026-12-08 (white-label: brand slots from app-profile + fixed "Powered by Mifos Initiative" on sign-in — FR-BRAND-01/02) · enrich_staleness: stale (signin) |
| 4 | center | — | P0 | — | v1 | ✅ | ✅ | — |
| 5 | checker-inbox-task | — | P0 | — | v1 | ✅ | ✅ | — |
| 6 | client | — | P0 | — | v1 | ✅ | ✅ | — |
| 7 | collectionSheet | — | P0 | — | v1 | ✅ | ✅ | v1 as built; screens/individualCollectionSheet imported 2026-12-10 (as built + audit) · enhanced 2026-12-10 (D12/D13 MIFOSAC-868/869 — Today list, people not loans, blank + one-tap Paid, part-payment sheet, attendance, review per currency, save online first then on the phone, receipt — FR-COL-01..08) · enrich_staleness: stale |
| 8 | data-table | — | P0 | — | v1 | ✅ | ❌ | — |
| 9 | document | — | P0 | — | v1 | ✅ | ✅ | — |
| 10 | groups | — | P0 | — | v1 | ✅ | ✅ | — |
| 11 | loan | — | P0 | — | v1 | ✅ | ✅ | — |
| 12 | note | — | P0 | — | v1 | ✅ | ✅ | — |
| 13 | offline | — | P0 | — | v1 | ✅ | ✅ | — |
| 14 | path-tracking | — | P0 | — | v1 | ✅ | ✅ | — |
| 15 | recurringDeposit | — | P0 | — | v1 | ✅ | ✅ | — |
| 16 | report | — | P0 | — | v1 | ✅ | ✅ | — |
| 17 | savings | — | P0 | — | v1 | ✅ | ✅ | — |
| 18 | search-record | — | P0 | — | v1 | ✅ | ✅ | — |
| 19 | search | search | P0 | signin, home | v2 | ❌ | ❌ | imported 2026-12-08 (as built, feature/home/search) · enhanced 2026-12-08 (D5 MIFOSAC-861 — focused search view, recent searches + recently opened, type chips by permission incl. Centres, search as you type, results grouped by type, device + server results, offline and error lines; Exact match and the create FAB removed — FR-SRCH-01..06) · enrich_staleness: stale |
| 20 | settings | — | P0 | — | v1 | ✅ | ✅ | — |
| 21 | home | home | P0 | signin, search, clientList, individualCollectionSheet, checkerInbox, syncAndDrafts, runReports | v2 | ❌ | ❌ | enhanced 2026-12-08 (D4 MIFOSAC-860 — Home per role from the approved Stitch frames: field officer, supervisor, + report viewer; navigation bar / rail / drawer by window; avatar menu; no-meetings, all-caught-up, first-sync and sync-failed states — FR-HOME-01..08) · enrich_staleness: stale |
| 22 | offlineSync | offlineSync | P1 | settings, clientList, individualCollectionSheet | v2 | ❌ | ❌ | scaffold · enhanced 2026-12-08 (D2 MIFOSAC-858: first-run "Get ready for offline" after the first sign-in, Download now / Later, pause and resume — FR-OFF-09/10) · enrich_staleness: stale |
| 23 | profile | account | P1 | signin, home, serverConfig, settings | v2 | ❌ | ❌ | scaffold · enrich_staleness: stale |
| 24 | onboarding | authentication | P1 | signin, serverConfig | v2 | ❌ | ❌ | enhanced 2026-11-05 (privacy: Allow / Continue without + Terms link) · enhanced 2026-11-05 (design: fixed bottom action bar, shared-axis page transition, 32dp mark — FR-ONB-08) · enhanced 2026-12-07 (D1 redesign MIFOSAC-857: per-platform intro sets, mobile "Before you start" permissions, privacy page restyled, Lottie heroes — FR-ONB-02/03/09/10) · enriched 2026-12-07 (12 states, 37 tests) · mockups stale (new design in Stitch project 7827654798820675169, 18 screens) · enhanced 2026-12-08 (white-label: "Powered by Mifos Initiative" on every page at every width, brand slots from app-profile — FR-BRAND-01/02) · enrich_staleness: stale |
| 25 | appLock | authentication | P0 | signin, offlineSync, settings | v2 | ❌ | ❌ | added 2026-12-08 (D3 MIFOSAC-859: set passcode, fingerprint/face offer, lock screen with one platform-native unlock, passcode pad with a 5-attempt limit, auto-lock, Settings › Security — FR-LOCK-01..07, NFR-LOCK-01; owns the Unlock screen moved from signin FR-SIGN-03; binds core-base/security BiometricAuthenticator · SecureAuthManager · SessionManager) · enhanced 2026-12-08 (white-label: brand band from app-profile + fixed "Powered by Mifos Initiative" on lock and set passcode — FR-BRAND-01/02) · enrich_staleness: stale |
