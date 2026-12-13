# Current Work

<!-- session-handoff:begin (written by core/scripts/session-handoff.sh — do not hand-edit) -->
## Last Conversation

- project: mifos-x/kmp-project-template
- session_name: kmp-project-template
- session_id: 348bcd72-3b3e-4e39-aa60-e945930ba49a
- title: kmp-project-template
- account: mbs
- machine: Rajans-MacBook-Pro-4
- saved_at: 2026-12-11T11:51:39Z
- resume: claude-switch mbs --resume 348bcd72-3b3e-4e39-aa60-e945930ba49a

### Where we left off

- You: continie
- You: kill the shell wait
- You: release reousrces you where using
- You: ./gradlew --stop
- You: update ticket of what we have done and then we gonna restart the system
- Claude (last reply): I added a progress comment to KMPPT-106 (comment 156453); its status stays **In Progress**. The comment covers:
<!-- session-handoff:end -->

**Last Updated**: 2026-12-13
**Active Project**: mifos-x/kmp-project-template (white-label KMP template)
**Session branches**: source=`session-kmp-project-template-20261213205610866` (work merged via #335) · framework=`session-framework-20261211181723554` → PR #446 · workspace=`session-mifos-x-20261211181723554` → PR #53
**written_at**: 2026-12-13T16:49:32Z

---

## This session — KMPPT ticket hygiene (all merged into `openMF/kmp-project-template` `dev`)

| Ticket | What | PR | Merge | Jira |
|---|---|---|---|---|
| KMPPT-107 / 108 | SQLCipher DB encryption + in-place plaintext→encrypted migration, desktop OS credential store, authenticated field crypto; core-base security-boundary gate | #331 | `4c5bb7cb` | Done |
| KMPPT-99 | Move secure settings off deprecated `androidx.security-crypto` — `EncryptingSettings` decorator over `FieldEncryptor` (AES-256-GCM v2), legacy `EncryptedSharedPreferences` → `secure_prefs_v2` migration | #333 | `6ad94f07` | Done |
| KMPPT-98 | Wire `verifyRoborazziDesktop` into CI as the `Screenshot Goldens` Quality-Gate job | #334 | `60cf0634` | Done |
| KMPPT-37 | Unit test for `core-base/database` `AppDatabaseFactory` (template-owned); `core/` converters excluded as fork-owned | #335 | `b53db2fa` | Done |

iOS-timing question answered: the >40-min iOS PR check is `fastlane ios build_ios` ≈ 32 min = a full-graph Kotlin/Native framework compile with uncached outputs (actionhub `pr-check-v2` level, not this repo).

---

## Principles reaffirmed this session (user-flagged — see MEMORY)

- **Strict white-label scope** ([[white-label-strict-scope]]): template work tests/touches only
  **template-owned / framework-shared** surfaces (`core-base/**`, build-logic, infra); `core/**` is
  **fork-owned** demo code (banking/currency/fintech converters, DAOs, screens) and is out of scope,
  even when a ticket's text lists it. Decide from the aim, don't ask to confirm scope. KMPPT-37
  delivered only the `core-base/database` half for exactly this reason.
- **Template fixes flow upstream** ([[template-first-shared-fixes]]) and the **source PR is the one we
  merge** ([[merge-source-pr-only]]) — the maintainer merges workspace/framework PRs. The `dev`
  base-branch policy blocks author self-merge; #333/#334/#335 all merged by a maintainer.

## KMPPT-98 screenshot-goldens design (durable context)

- Compose Desktop renders via Skiko: layout + content match across OSes but **sub-pixel glyph
  positioning does not** — every golden differs macOS↔Linux (~1.7%+ on text-dense screens). So the
  committed goldens are **Linux-canonical** (recorded on CI via `record-goldens.yml`), verified
  same-renderer, with a tight 0.5% `changeThreshold` for runner jitter.
- Brand-header previews read `BuildKonfig.APP_DISPLAY_NAME` ← gitignored `gradle/fork.properties`; the
  verify + record jobs run `ruby scripts/white-label/derive.rb` first, else a fresh CI clone renders the
  placeholder "App Toolkit" instead of the app-profile brand.
- CI flakes to expect: transient Maven Central **429** fails Spotless/Kover intermittently — cleared by
  a re-run, no source change.

## Known follow-ups (not actioned)

- **`FintechTypeConverters` (core/database) is dead code** — registered in `@Database` via
  `@DbConverters` but no `@Entity` column uses its types (`Map<String,Double>` / `List<RatePointPair>`),
  so Room never invokes it (rate-history serialises JSON by hand into a `String` column). Fork-owned →
  separate cleanup PR if desired.
- iOS CI-perf ticket (Kotlin/Native framework caching / single-arch in actionhub `pr-check-v2`) — **not
  yet filed**.
- Open KMPPT board (not ours / later): KMPPT-6, 7, 21 (desktop deploy), 94 (EPIC-01), 112 (fork-quickstart
  doc drift); KMPPT-87/88 In Review.

<!-- Earlier (Nov 2026) #317 template-release / mifos-pay #2072 sync thread removed from this snapshot;
     recover it from git history if that work resumes. -->

