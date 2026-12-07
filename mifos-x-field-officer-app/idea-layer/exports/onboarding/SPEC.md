<!--
generated_by: /idea-feature-export-spec
generated_at: 2026-12-07T11:00:00Z
feature_id: onboarding
generated_from_feature_version: "2.0"
generated_from_contract_version: "—"
prior_version: "2026-11-05T06:40:00Z"
sources:
  - screens/onboarding/docs.yaml
  - screens/onboarding/ui.yaml
  - screens/onboarding/api.yaml
  - screens/onboarding/flow.yaml
  - screens/onboarding/data-flow.yaml
  - screens/onboarding/demo-data.yaml
  - screens/onboarding/tests.yaml
  - _strings/strings.yaml (screens.onboarding.*)
  - components.yaml (lottie_hero, brand_row, stepper, permission_row, badge_row)
  - design-system/design-tokens.yaml
  - design-system/app-shell.yaml
  - mockups/onboarding/stitch/MANIFEST.yaml (v2, 18 screens)
  - mockups/onboarding/heroes/*.gen.yaml + lottie/*.json
  - REQUIREMENTS.md (FR-ONB-01..10, NFR-ONB-01, FR-SET-PRIV-01)
design_tier_consumed: stitch          # RULE-UI-SOURCE-001 US9 — Stitch project 7827654798820675169
regen_reason: "2026-12-07 D1 redesign (MIFOSAC-857): per-platform page sets, Before you start permissions, desktop notifications row, web install step, one-character heroes with Lottie overlays, privacy restyled (behaviour unchanged), 37 test scenarios"
-->

# SPEC — Onboarding

First-run onboarding, shown ONCE per device before sign-in, with a **page set per platform**. Android/iOS:
four intro pages (Work anywhere, even offline · Your day, planned · Capture on the spot · Only what your role
needs), then **Before you start** (location, camera, notifications — one at a time, each with a reason, never
blocking), then **Your privacy**. Desktop: three steps (Your branch at a glance · Review and approve faster ·
Works offline too, with an optional notifications row), then privacy. Web: three steps (Open from any browser ·
Your role, your tools · In the field? Use the app, with store badges and a QR code), then privacy. The privacy
page behaves exactly as shipped: both switches OFF; **Allow and get started** saves both ON; **Continue
without sharing / Continue with my choices** saves them as shown; either marks onboarding done (last) and opens
sign-in. One illustration character (a woman field officer in an indigo saree) runs through every hero; each
intro hero is the Stitch key frame with a calm Lottie overlay (Compottie), static under reduce motion.

| | |
|---|---|
| Feature id | `onboarding` |
| Module | `feature/onboarding` (fork module) |
| Route | `OnboardingRoute` (no params) — the `RootNavState.ShowOnboarding` destination |
| Bottom nav | **no** — full screen, no top bar, no drawer, no FAB (`ui.yaml#shell`) |
| Business logic | `composite` — `local_only_prefs`, `OFFLINE_LOCAL_ONLY`; no network; `core/platform` permission bridge |
| Version | 2.0 (D1 redesign, MIFOSAC-857) |

## Decisions (docs.yaml)

| id | decision |
|---|---|
| per-platform-page-sets | platform (android/ios → Mobile, desktop → Desktop, js/wasmJs → Web) decides the page set; window width decides only the layout. Mobile: Offline, Planned, Capture, Role, Permissions, Privacy. Desktop: DeskGlance, DeskApprove, DeskOffline, Privacy. Web: WebBrowser, WebRole, WebApp, Privacy |
| permissions-just-in-time-never-blocking | Before you start: one row per permission with its own Allow (one system dialog at a time); Continue / Not now always move on; refusal shows how to enable later (Settings button for DeniedPermanently); onboarding stores nothing about permissions; Skip passes this page too. Desktop: notifications row only; web: none |
| web-install-step | Google Play badge → `AppOrgLinks["play_store"]`, App Store badge → `AppOrgLinks["app_store"]` (new tab; hidden when unset); QR of `AppOrgLinks["product"]` with "Scan to install" |
| one-character-lottie-heroes | Stitch key frame + transparent Lottie overlay (`files/onboarding/{page}.json`, ≤150 KB, 4 s loop, no sound), plays only while its page is settled; reduce motion → key frame only; privacy hero static |
| shown-once-before-signin | either privacy button → `setFirstTimeState(false)` → RootNav resolves to Auth; sign-out never resets it |
| consent-off-until-chosen | both switches start OFF in memory; Allow saves both ON; Continue saves as shown; leaving without either saves nothing |
| consent-allow-or-continue-without | two EQUALLY VISIBLE buttons; compact stacked full-width (Allow above); wide side by side bottom-end (Continue left of Allow) |
| privacy-copy-2026-12-07 | title "Your privacy", lead "Choose what this app may share to help improve it. You can change this any time." (approved Stitch); switch descriptions keep the shipped, more specific wording |
| agreement-line-terms-and-privacy | ONE `Text` tagged `onboarding_agreement` with inline `LinkAnnotation` spans (Terms & Conditions → `AppOrgLinks["terms"]`, Privacy Policy → `AppPrivacyConfig.PRIVACY_POLICY_URL`, both in-app) |
| layout-compact-and-wide | compact: full-bleed hero from behind the status bar (~57% intro / ~30% permissions+privacy), institution row + Skip over it, 32sp headline + 16sp body with 24dp padding, dots + 56dp full-width button pinned 24dp from the bottom (≤32dp gap above). medium: same, centred at 560dp. expanded (≥840dp): hero panel ~55% left, content right vertically centred — stepper, 40sp headline, 18sp body; "Powered by Mifos" bottom-start; Back / Next bottom-end |
| shared-axis-page-transition | `KptSharedAxis` forward/back (`durationLong1`); hero at ~0.8× of the text; institution row, stepper, bottom bar never slide; button crossfade (`durationMedium1`); reduce motion → crossfade |
| skip-lands-on-privacy | Skip from any intro page → privacy (passes Before you start on mobile) |
| institution-branding | top-start mark = institution logo + name; Mifos X mark + app name until server branding is known |
| consent-applies-through-existing-applier | onboarding only writes the stored choices; `PrivacyConsentApplier` applies them |
| instance-link-optional | "Connect to your Mifos instance" → `serverConfig`; back returns to privacy |
| full-screen-shell | no top app bar, no bottom navigation, no drawer |
| first-run-via-template-seam | `app-profile/app.yaml#security.first_run_onboarding` → `AppSecurityConfig.FIRST_RUN_ONBOARDING` → `UserData.DEFAULT.firstTimeUser` (done) |

## App-Shell

Resolved against `design-system/app-shell.yaml` with the `ui.yaml#shell` override: **bottom navigation hidden ·
top app bar hidden · FAB hidden · drawer not accessible**. The compact hero draws behind the status bar
(edge-to-edge; status-bar icons dark on the light tonal hero); content and bottom bar respect the safe area.
No snackbar host — the save error is inline (`save_failed_text`).

## Layout + Motion (ui.yaml#layout, #motion)

| Width | Regions |
|---|---|
| compact < 600dp | **hero** (full-bleed, `ContentScale.Crop`; intro heroes bottom-anchored, permissions/privacy top-anchored; height ~57% intro / ~30% small hero) with `institution_mark` top-start + `skip` top-end over it · **content** (scrolls; 24dp padding) · **bottom bar** (fixed; dots, then the page's buttons) |
| medium 600–839dp | the compact column centred at 560dp max width |
| expanded ≥ 840dp | **hero panel** left ~55%, full height, centred crop · **content panel** right, vertically centred: institution row + Skip at top, stepper, title, body, extra rows · footer: `powered_by` start, Back + Next/Get started end (privacy: Continue + Allow) |

Motion: page content shared-axis X (450ms), hero parallax ~0.8×; Lottie overlay plays only while its page is
settled and visible, pauses on leave/background; reduce motion → static key frame and crossfade page changes;
permission Allow → check morph 250ms.

## Screens

| Screen | ViewModel | States (ui.yaml) | Description |
|---|---|---|---|
| `OnboardingScreen` | `OnboardingViewModel` | intro_offline, intro_planned, intro_capture, intro_role, permissions, desk_glance, desk_approve, desk_offline, web_browser, web_role, web_app, privacy | One screen, one ViewModel: a pager whose page set depends on the platform (mobile 6, desktop 4, web 4; privacy last on all) |

All states are `content`. In-place conditions (`state_compositions`): **permissions** — `row_granted` (Allow →
check "Allowed"), `row_denied` (denied text + Settings); **desk_offline** — `notifications_granted`,
`notifications_denied` (Get started stays enabled); **privacy** — `choice_on` (Continue relabels), `saving`
(buttons, switches, link, Back disabled), `save_failed` (error text, buttons re-enabled).

## Components (ui.yaml → testTag)

| Component | testTag | States | Contents |
|---|---|---|---|
| pager | `onboarding_pager` | all | the platform page set; swipe = Next / back on touch, never saves; back on page 1 → system, nothing stored |
| hero | `onboarding_hero` | intro + desk + web pages | `lottie_hero`: key frame `Res.drawable.onboarding_{page}_hero` (WebP) + overlay `files/onboarding/{lottie}.json`; decorative |
| hero_small | `onboarding_hero_small` | permissions, privacy | small hero (~30% compact), top-anchored crop; privacy hero static |
| institution_mark | `onboarding_institution` | all | logo 24dp + institution name (titleSmall) on the hero; Mifos X default |
| skip | `onboarding_skip` | all intro/step pages | "Skip" → privacy |
| stepper | `onboarding_stepper` | desk + web pages, privacy (expanded) | 1 · 2 · 3 · 4, current filled `primary`; "Step n of N"; not focusable |
| intro_title / intro_body | `onboarding_title` / `onboarding_body` | intro + step pages | strings `{offline,planned,capture,role,desk_glance,desk_approve,desk_offline,web_browser,web_role,web_app}_{title,body}`; title is a heading |
| page_indicator | `onboarding_page_indicator` | mobile pages (compact/medium) | dots; active pill `primary` 24dp; "Page n of 6" |
| back | `onboarding_back` | step 2+ and privacy (expanded) | "Back" text button |
| next | `onboarding_next` | intro + step pages | "Next"; "Get started" on Role / DeskOffline / WebApp; 56dp pill |
| permissions_title | `onboarding_permissions_title` | permissions | "Before you start" |
| permission_location / _camera / _notifications | `onboarding_permission_location` / `_camera` / `_notifications` | permissions | M3 list row: tonal circle icon, name, reason, tonal Allow → check "Allowed" |
| permission_denied_text + open_settings_link | `onboarding_permission_denied` / `onboarding_open_settings` | permissions, desk_offline | "Not allowed. You can turn this on later in Settings." + "Settings" (DeniedPermanently) |
| permissions_later_note | `onboarding_permissions_later` | permissions | "You can change these later in Settings." |
| permissions_continue / permissions_not_now | `onboarding_permissions_continue` / `onboarding_permissions_not_now` | permissions | full-width "Continue" + text "Not now" — both → privacy |
| desktop_notifications_row | `onboarding_desktop_notifications` | desk_offline | "Notifications" — "Tell me about approvals and sync" — Allow / Allowed / Not allowed + Settings |
| store_badges | `onboarding_store_badges` | web_app | Google Play badge (+ App Store when configured) → listing in a new tab |
| install_qr | `onboarding_install_qr` | web_app | qrose QR of `AppOrgLinks["product"]`, caption "Scan to install" |
| powered_by | `onboarding_powered_by` | desk + web pages, privacy (expanded) | "Powered by Mifos" |
| privacy_title / privacy_lead | `onboarding_privacy_title` / `onboarding_privacy_lead` | privacy | "Your privacy" · "Choose what this app may share to help improve it. You can change this any time." |
| analytics_switch / crash_reports_switch | `onboarding_analytics_switch` / `onboarding_crash_reports_switch` | privacy | M3 switch rows, default **OFF**, one toggleable node each |
| no_client_data_note | `onboarding_no_client_data` | privacy | shield callout, `secondaryContainer` |
| agreement_text | `onboarding_agreement` | privacy | annotated text, two in-app link spans tapped by text |
| settings_later_note | `onboarding_settings_later` | privacy | "You can change this later in Settings." |
| connect_instance_link | `onboarding_connect_instance` | privacy | → `serverConfig` |
| save_failed_text | `onboarding_save_failed` | privacy (save_failed) | "Couldn't save your choices. Try again." — error colour, polite live region |
| allow_get_started | `onboarding_allow_get_started` | privacy | filled, 56dp; saves both ON, `setFirstTimeState(false)` LAST |
| continue_choices | `onboarding_continue_choices` | privacy | outlined, same size; "Continue without sharing" / "Continue with my choices"; saves as shown |

## State Model

### OnboardingViewModel

- **State**: OnboardingState — platform: OnboardingPlatform, pages: List<OnboardingPage>, pageIndex: Int, permissions: Map<Permission, PermissionStatus>, analytics: Boolean, crashReports: Boolean, saving: Boolean, saveFailed: Boolean
- **Defaults**: platform = `currentOnboardingPlatform()` (expect/actual) · pages = `pagesFor(platform)` · pageIndex = 0 · permissions = empty (NotAsked) · analytics = false · crashReports = false · saving = false · saveFailed = false
- **Derived**: page = `pages[pageIndex]` · continueLabel = `if (analytics || crashReports) ContinueWithChoices else ContinueWithout` · nextLabel = GetStarted on the last page before Permissions/Privacy, else Next
- **ScreenState**: OnboardingPage — Offline, Planned, Capture, Role, Permissions, DeskGlance, DeskApprove, DeskOffline, WebBrowser, WebRole, WebApp, Privacy
- **PermissionStatus**: NotAsked, Requesting, Granted, Denied, DeniedPermanently
- **Errors**: OnboardingError — LocalWriteFailed (retry=true, `screens.onboarding.save_failed`)
- **Events**: OnboardingEvent — OpenUrlInApp(url: String), OpenUrl(url: String), OpenServerConfig, ExitApp
- **Actions**: Next · Back · Skip · RequestPermission(permission: Permission) · OpenAppSettings · PermissionsDone · OpenStore(store: Store) · SetAnalytics(granted: Boolean) · SetCrashReports(granted: Boolean) · OpenTerms · OpenPrivacyPolicy · OpenServerConfig · AllowAll · ContinueWithChoices
- **DI**: UserDataRepository · UrlLauncher · PermissionRequester

| vm_action | signature | mutation / effect | error handling |
|---|---|---|---|
| NextPage | `fun next()` | pageIndex + 1 within the platform set | AlreadyOnLastPage → no-op |
| PreviousPage | `fun back()` | pageIndex − 1; first page → `ExitApp`, nothing saved | FirstPage → system closes app |
| Skip | `fun skip()` | pageIndex = Privacy | AlreadyOnPrivacy → no-op |
| RefreshPermissions | `fun refreshPermissions()` | permissions[p] = Granted when `isGranted`, else keep/NotAsked (on entering Permissions / DeskOffline, and on resume) | isGranted never throws |
| RequestPermission | `suspend fun requestPermission(permission: Permission)` | Requesting → `PermissionRequester.request(listOf(p))` → Granted / Denied / DeniedPermanently | Denied → perm_denied; DeniedPermanently → + Settings button |
| OpenAppSettings | `fun openAppSettings()` | `PermissionRequester.openAppSettings()`; RefreshPermissions on resume | desktop/web no-op; button only where refusal can happen |
| PermissionsDone | `fun permissionsDone()` | pageIndex = Privacy | never blocked |
| OpenStore | `fun openStore(store: Store)` | `OpenUrl(AppOrgLinks["play_store" \| "app_store"])` | badge not rendered when link null |
| AnalyticsToggled / CrashReportsToggled | `fun setAnalytics(granted)` / `fun setCrashReports(granted)` | in memory; continueLabel derived | disabled while saving |
| OpenTerms / OpenPrivacyPolicy | `fun openTerms()` / `fun openPrivacyPolicy()` | `OpenUrlInApp(...)` → `UrlLauncher.launchInApp` | NoBrowserAvailable caught |
| OpenServerConfig | `fun openServerConfig()` | `OpenServerConfig` → ServerConfigRoute | disabled while saving |
| AllowAll | `suspend fun allowAll(): Result<Unit>` | both true; saving → `setAnalyticsConsent(true)` → `setCrashReportingConsent(true)` → `setFirstTimeState(false)` LAST | LocalWriteFailed → saveFailed, `setFirstTimeState` not called |
| ContinueWithChoices | `suspend fun continueWithChoices(): Result<Unit>` | saving → `setAnalyticsConsent(analytics)` → `setCrashReportingConsent(crashReports)` → `setFirstTimeState(false)` LAST | LocalWriteFailed → saveFailed, `setFirstTimeState` not called |

## Capabilities

### key-value-preferences

`multiplatform-settings` 1.3.0 via `core/datastore` / `UserDataRepository` — the three consent writes, `setFirstTimeState(false)` LAST. Error: `LocalWriteFailed`.

### runtime-permission

`core/platform` `PermissionRequester(AppContext)` — `isGranted`, `request` → Granted | Denied | DeniedPermanently, `openAppSettings`. Android actual real; **iOS actual missing** (nonAndroidMain returns Granted — precondition `ios-permission-actual`, upstream to kmp-project-template); desktop/web return Granted. Errors: `PermissionDenied`, `PermissionDeniedPermanently`.

### open-url

`cmp-open-url` 3.5.34 via `UrlLauncher` — `launchInApp` for Terms / Privacy Policy; `openUrl` (new tab) for store badges. Error: `NoBrowserAvailable`.

### lottie-animation

Compottie 2.4.0 — `rememberLottieComposition(JsonString(Res.readBytes("files/onboarding/{page}.json")))` + `rememberLottiePainter(isPlaying = settled && !reduceMotion, iterations = Compottie.IterateForever)` drawn over the key frame with the same `ContentScale.Crop` + alignment (overlay canvas = key-frame size). Error: `LottieParseFailed` → key frame only.

### qr-code

`qrose` 1.1.2 (catalog `qrose`) — `rememberQrCodePainter(AppOrgLinks["product"])`, onSurface on surface (web step 3 only).

### motion

`core-base/ui` `KptSharedAxis` + `MaterialTheme.motion` durations — no feature-local animation spec.

## API Endpoints (0)

| Function | Method | Params | Response | Errors | Table |
|---|---|---|---|---|---|
| (none) | — | — | — | — | — |

Pre-auth and local-only. Local reads, platform calls and writes are in `API.md`.

## Dependencies (Tier 2)

| Feature | Type | Required | Check |
|---|---|---|---|
| signin | navigation | true | Allow and get started / Continue land there via RootNav Auth |
| serverConfig | navigation | false | feature/settings ServerConfigRoute (Connect to your Mifos instance) |
| settings | data | false | feature/settings PrivacySheet — FR-SET-PRIV-01 (shipped), backs settings_later_note |

Services: `UserDataRepository` · `UrlLauncher` · `PermissionRequester` · shared entity `UserData`.

## Navigation (flow.yaml)

- **Route**: OnboardingRoute()
- **From**: rootNav — `RootNavState.ShowOnboarding` (`userData.firstTimeUser == true`); first page = the platform set's first page
- **To**: signin, serverConfig

| Trigger | Target | Type |
|---|---|---|
| Allow and get started saved | signin | replace_root (both consents ON) |
| Continue saved | signin | replace_root (consents as shown) |
| Connect to your Mifos instance | serverConfig | push |
| Terms & Conditions / Privacy Policy spans | `AppOrgLinks["terms"]` / `AppPrivacyConfig.PRIVACY_POLICY_URL` | in-app |
| Google Play / App Store badge (web) | `AppOrgLinks["play_store"]` / `["app_store"]` | new tab |
| Settings on a refused permission | app system settings | external |
| System back on the first page | — | exit_app (nothing saved) |

Transitions per platform: mobile `m_next_1..4`, `m_perm_*`, `m_perm_continue`, `m_back_2..6`, `m_skip`; desktop
`d_next_1..3`, `d_notify`, `d_back_2..4`, `d_skip`; web `w_next_1..3`, `w_play`, `w_appstore`, `w_back_2..4`,
`w_skip`; privacy `toggle`, `allow_get_started`, `continue_choices`, `save_failed`, `open_server_config`,
`open_terms`, `open_privacy_policy`. Journey `field-officer-first-run`.

## Flow Logic (4 decisions)

| Decision | Condition | True Path | False Path | Impl |
|---|---|---|---|---|
| allow_get_started saved | all three writes succeed | signin (replace_root); both ON | stay, save_failed_text | `OnboardingViewModel:allowAll()` |
| continue_choices saved | all three writes succeed | signin (replace_root); as shown | stay, save_failed_text | `OnboardingViewModel:continueWithChoices()` |
| connect_instance_link | tapped on privacy | serverConfig (push) | — | `OnboardingEvent.OpenServerConfig` |
| system back on the first page | pageIndex == 0 | exit app, nothing saved | previous page | `OnboardingViewModel:back()` |

## Design (Stitch, consumed per state)

18 approved screens, Stitch project 7827654798820675169 (`mockups/onboarding/stitch/MANIFEST.yaml` v2): mobile
01–05 + 12 (+ choice_on, save_failed), desktop 06–08 (+ notifications granted / denied) + 12--desktop, web 09–11
+ 12--web. Mobile screens are responsive (md: 560dp column; lg: split layout), checked at 412px and 1440px.
Visual system: one character — a woman field officer in an indigo saree with a phone and shoulder bag — warm
flat editorial art in indigo #4338CA, amber and emerald on soft tonal backgrounds; Outfit type. Hero key frames
`mockups/onboarding/heroes/*.webp` (12, 24–50 KB) and overlays `mockups/onboarding/lottie/*.json` (11, 3–8 KB),
each with a `.gen.yaml` sidecar (crop, timing, licence).

## Testing

`tests.yaml` — 37 scenarios (14 high · 19 medium · 4 low). Implement as `OnboardingViewModelTest` (page set per
platform, paging, skip, permission state machine with a fake PermissionRequester, store links, AllowAll /
ContinueWithChoices write order, LocalWriteFailed), `OnboardingScreenUiTest` (testTags per page, both switches
OFF, permission row states, stepper/dots by width, buttons equally sized), previews + Roborazzi goldens per
state (compact + expanded), Maestro happy path on Android.

| ID | Scenario | Priority |
|---|---|---|
| intro_offline_fresh_install_opens_onboarding | fresh install opens page 1 "Work anywhere, even offline", hero ~57%, "Page 1 of 6" | high |
| intro_offline_next_through_mobile_set | Next ×3 then Get started reaches Before you start | high |
| intro_offline_skip_lands_on_privacy | Skip from page 2 → privacy; no permission dialog; switches OFF | high |
| intro_planned_back_and_swipe | back / swipe match Next / back; nothing saved | medium |
| intro_offline_layout_no_empty_band | hero behind status bar; ≤32dp gap; bottom bar pinned | medium |
| intro_offline_hero_lottie_plays_and_pauses | overlay plays on its page only; pauses in background | medium |
| intro_offline_reduce_motion_static | reduce motion → key frame, crossfade | medium |
| intro_offline_page_transition_shared_axis | shared-axis X with hero parallax; chrome does not move | low |
| permissions_allow_location_shows_check | one dialog; Allow → check | high |
| permissions_denied_shows_how_to_enable | denied → help text; Continue enabled | high |
| permissions_denied_permanently_opens_settings | Settings opens; row updates on return | medium |
| permissions_already_granted_shows_check | granted row shows Allowed without a dialog | low |
| permissions_not_now_moves_on | Not now → privacy; nothing stored | high |
| permissions_continue_never_blocks | mixed answers → privacy; back keeps row states | medium |
| desk_glance_desktop_set | split layout, stepper 1 of 4, Back from step 2, no permissions page | high |
| desk_offline_notifications_allowed | Allowed check; Get started → privacy | medium |
| desk_offline_notifications_declined | Not allowed + Settings; Get started enabled | medium |
| desk_glance_narrow_window_stacks | narrow desktop window → compact column | low |
| web_browser_web_set | three web steps; no permission requests | high |
| web_app_store_badges_and_qr | Play badge opens listing in new tab; App Store hidden; QR encodes product page | medium |
| privacy_page_last_on_every_platform | privacy last on all platforms; both OFF; agreement line | high |
| privacy_allow_get_started_saves_both_on | both stored true; `setFirstTimeState` last; sign-in | high |
| privacy_finishing_buttons_visible_without_scroll | 360×640: buttons visible without scroll | high |
| privacy_wide_buttons_side_by_side | expanded: side-by-side buttons bottom-end, stepper last step | medium |
| privacy_continue_without_saves_both_off | both stored false; sign-in | high |
| privacy_continue_with_one_on_saves_crash_reports_only | crash only; "Continue with my choices" | high |
| privacy_continue_label_follows_switches | label follows switches | medium |
| privacy_shown_once_after_finishing | relaunch → sign-in | high |
| privacy_consent_survives_sign_out | consent survives sign-out | medium |
| intro_offline_leave_without_choosing | back from page 1 saves nothing | medium |
| privacy_back_keeps_switch_values_in_memory | back to Before you start keeps switches in memory | medium |
| privacy_save_failed_keeps_page | write throws → inline error; not marked done | medium |
| privacy_open_terms_in_app | Terms in-app | medium |
| privacy_open_privacy_policy_in_app | Privacy Policy in-app | medium |
| privacy_connect_instance_and_back | Server config and back | low |
| privacy_change_later_in_settings_privacy | Settings → Privacy toggles the same consent | medium |
| intro_offline_accessibility_labels | headings, page/step announcements, permission row states, switches, link spans | medium |

## Known Gaps

| Gap | Why | Rendered as |
|---|---|---|
| iOS permission actual | `PermissionRequester` nonAndroidMain returns Granted; iOS would show Allowed without asking | precondition `ios-permission-actual`; upstream draft PR to kmp-project-template (core/platform is template-derived) |
| Store links | `app-profile/app.yaml#org.links` has no `play_store` / `app_store` | add `play_store` with the build; App Store badge hidden until an iOS listing exists |
| App Store badge art | Apple's badge host unreachable on 2026-12-07 | `store_badges_art.gen.yaml#files.app_store: pending` |
| Character-level motion | key frames are flat Stitch rasters, so overlays animate accents, not the character's own parts | full vector rework stays under MIFOSAC-831 |
