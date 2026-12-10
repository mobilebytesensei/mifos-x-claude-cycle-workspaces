# Product Roadmap — mifos-x-field-officer-app

## v1.0 — Core (MVP)
**Status**: ✅ Complete | **Features**: 20

Features: about,activate,auth,center,checker-inbox-task,client,collectionSheet,data-table,document,groups,loan,note,offline,path-tracking,recurringDeposit,report,savings,search,search-record,settings

## v2.0 — Enhanced
**Status**: 🔄 In progress | **Features**: 4 | **Target**: —

Features: home (dashboard), offlineSync (Settings → Offline sync — replaces the v1 `offline` drawer screen), profile (opened from the Home avatar — replaces the removed drawer header), onboarding (first run, before sign-in — per-platform intro pages, mobile "Before you start" permissions, analytics / crash-report consent both OFF by default; D1 redesign 2026-12-07, Field Operations 1.0)

Also in v2 (Field Operations 1.0, D2 + D2a, 2026-12-08): sign-in redesigned in the D1 visual system with a Server link and offline passcode sign-in; server configuration becomes demo instances + your own servers (Test connection, Try as role, safe switching); a first sign-in continues to "Get ready for offline" (offlineSync) and then the app lock.

Also in v2 (Field Operations 1.0, D3, 2026-12-08): the app lock becomes its own feature `appLock` — set a passcode after the first-run download, optional fingerprint/face unlock, a clean lock screen with one platform-native unlock (it replaces the returning-user path that used to land on sign-in), a 5-attempt limit, auto-lock, and Settings › Security. One commonMain feature module replaces the Android-only `libs/mifos-passcode`.

Also in v2 (Field Operations 1.0, D4, 2026-12-08): the app shell and Home are finalised for every role — Home answers "what do I do today" for a field officer, leads with approvals for a supervisor, and offers Find a client and reports to a read-only user; navigation becomes a bottom bar, rail or drawer depending on the window; the avatar opens the account menu (Profile, Settings, Offline & sync, Help, Sign out).

Also in v2 (Field Operations 1.0, D12 + D13, 2026-12-10): Collect is redesigned around the field officer's day — it opens on today's meetings and the clients due, a collection run lists people (not loans) who start blank until the officer taps Paid, Part or Not paid, meetings record attendance, Review shows totals per currency, and Save tries the server first and keeps the collection on the phone when there is no network.

Also in v2 (white-label, 2026-12-08): partners change only the product branding — logo, app name and organisation come from the app profile — while a fixed "Powered by Mifos Initiative" credit stays on sign-in, the lock screen, onboarding and About; each branded screen is checked with a test partner profile.

In progress with onboarding: Settings → Privacy sheet for analytics and crash reports (FR-SET-PRIV-01) — the onboarding privacy page promises the choice can be changed later; built in the same pass by porting the template's PrivacySheet into the fork-owned feature/settings.

## v3.0 — Scale
**Status**: ❌ Planned | **Features**: 0 | **Target**: —

Features: _(future scope)_
