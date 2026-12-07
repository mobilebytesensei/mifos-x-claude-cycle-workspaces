# Feature Registry — mifos-x-field-officer-app

> **Total**: 24 | **Designed**: 20 | **Implemented**: 20
> **Last Updated**: 2026-11-04

---

## Features

| # | Feature | Flow | Priority | Dependencies | Version | Designed | Impl | Status |
|:-:|---------|------|:--------:|-------------|:-------:|:--------:|:----:|--------|
| 1 | about | — | P0 | — | v1 | ✅ | ✅ | — |
| 2 | activate | — | P0 | — | v1 | ✅ | ✅ | — |
| 3 | auth | — | P0 | — | v1 | ✅ | ✅ | — |
| 4 | center | — | P0 | — | v1 | ✅ | ✅ | — |
| 5 | checker-inbox-task | — | P0 | — | v1 | ✅ | ✅ | — |
| 6 | client | — | P0 | — | v1 | ✅ | ✅ | — |
| 7 | collectionSheet | — | P0 | — | v1 | ✅ | ✅ | — |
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
| 19 | search | — | P0 | — | v1 | ✅ | ✅ | — |
| 20 | settings | — | P0 | — | v1 | ✅ | ✅ | — |
| 21 | home | home | P0 | signin, search, clientList, individualCollectionSheet, checkerInbox, syncAndDrafts, runReports | v2 | ❌ | ❌ | scaffold · enrich_staleness: stale |
| 22 | offlineSync | offlineSync | P1 | settings, clientList, individualCollectionSheet | v2 | ❌ | ❌ | scaffold · enrich_staleness: stale |
| 23 | profile | account | P1 | signin, home, serverConfig, settings | v2 | ❌ | ❌ | scaffold · enrich_staleness: stale |
| 24 | onboarding | authentication | P1 | signin, serverConfig | v2 | ❌ | ❌ | enhanced 2026-11-05 (privacy: Allow / Continue without + Terms link) · enhanced 2026-11-05 (design: fixed bottom action bar, shared-axis page transition, 32dp mark — FR-ONB-08) · enhanced 2026-12-07 (D1 redesign MIFOSAC-857: per-platform intro sets, mobile "Before you start" permissions, privacy page restyled, Lottie heroes — FR-ONB-02/03/09/10) · enriched 2026-12-07 (12 states, 37 tests) · mockups stale (new design in Stitch project 7827654798820675169, 18 screens) |
