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

**Last Updated**: 2026-12-14
**Active Project**: mifos-x/kmp-project-template (white-label KMP template)
**Session branches**: source=`session-kmp-project-template-20261214185200848` → PR #337 (KMPPT-115 web-target) · framework=`session-framework-20261211181723554` → PR #446 · workspace=`session-mifos-x-20261211181723554` → PR #53
**written_at**: 2026-12-14T00:00:00Z

---

## This session — KMPPT ticket hygiene (all merged into `openMF/kmp-project-template` `dev`)

| Ticket | What | PR | Merge | Jira |
|---|---|---|---|---|
| KMPPT-107 / 108 | SQLCipher DB encryption + in-place plaintext→encrypted migration, desktop OS credential store, authenticated field crypto; core-base security-boundary gate | #331 | `4c5bb7cb` | Done |
| KMPPT-99 | Move secure settings off deprecated `androidx.security-crypto` — `EncryptingSettings` decorator over `FieldEncryptor` (AES-256-GCM v2), legacy `EncryptedSharedPreferences` → `secure_prefs_v2` migration | #333 | `6ad94f07` | Done |
| KMPPT-98 | Wire `verifyRoborazziDesktop` into CI as the `Screenshot Goldens` Quality-Gate job | #334 | `60cf0634` | Done |
| KMPPT-37 | Unit test for `core-base/database` `AppDatabaseFactory` (template-owned); `core/` converters excluded as fork-owned | #335 | `b53db2fa` | Done |
| KMPPT-112 | Fork-onboarding doc drift → point fork-quickstart (Step 1 + Option B + G10) and `core-base/README` day-1 at the app-profile SoT; dropped the demo FRED key / `.env.local` step from the framework-shared README | #336 | `4e06a297` | Done |

Follow-up tickets filed this session: **KMPPT-113** (remove dead `FintechTypeConverters` — registered Room converter no entity uses) · **KMPPT-114** (iOS PR check ~35 min — cache the Kotlin/Native framework build in actionhub `pr-check-v2`).

### In progress — KMPPT-115 (web deploy target)

| Ticket | What | PR | Status |
|---|---|---|---|
| KMPPT-115 | Web deploy defaults to **Kotlin/Wasm compatibility mode** (wasm + JS fallback). `app-profile#web.target` (compatibility\|wasmJs\|js) is now first-class; new `deployment/_shared/scripts/web-target.sh` is the single SoT mapping target→Gradle task + dist dir. All `deployment/web/*` scripts/configs/CI resolve through it (gh-pages stays js by capability). Provider↔target capability map added to `DEPLOYMENT_PROVIDER_REGISTRY.yaml`; `/idea-deploy` gates target vs provider and **dispatches to the project `deployment/` script** (like Android/iOS), never re-implementing the build. New gate `framework-verify-web-target.sh` + canary. | #337 | In Progress |

**Web-deploy design (durable):** `js` vs `wasmJs` = JS-transpiled app vs WasmGC app (Skiko renderer is wasm either way). `compatibility` ships both + a loader (wasm on modern browsers, JS fallback) — Kotlin's recommendation for a shared Compose UI; the template default. The build task + dist dir are **never hardcoded** — resolved from `web.target` by `deployment/_shared/scripts/web-target.sh` (the SoT in the project `deployment/` tree, which every fork has). Host capability bounds the target: Cloudflare Pages = full parity (`_headers` COOP/COEP + `_worker.js` relay), GitHub Pages = `js` only (no custom headers). `kmp-project-template.pages.dev` is the live Cloudflare demo (deployment-layer `web.deploy_target: cloudflare-pages`).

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

## Known follow-ups

- **KMPPT-113** (filed) — remove dead `FintechTypeConverters`: registered in `@Database` via
  `@DbConverters` but no `@Entity` column uses its types, so Room never invokes it (rate-history
  serialises JSON by hand into a `String` column). Fork-owned cleanup.
- **KMPPT-114** (filed) — iOS PR check ~35 min: cache the Kotlin/Native framework build in actionhub
  `pr-check-v2` (and/or single-arch for PR validation). Fix lands in `mifos-x-actionhub`, not this repo.
- Open KMPPT board, On Deck (next picks): KMPPT-21 (desktop deploy), KMPPT-7 (Gradle Portal publish),
  KMPPT-6 (fork actions in another org). In Review (not ours): KMPPT-87, KMPPT-88.
- Confluence `Project · kmp-project-template` page (295141) — cumulative portfolio, still due a refresh to
  fold in the Dec security/testing/CI/docs PRs (#331/#333/#334/#335/#336).

<!-- Earlier (Nov 2026) #317 template-release / mifos-pay #2072 sync thread removed from this snapshot;
     recover it from git history if that work resumes. -->

