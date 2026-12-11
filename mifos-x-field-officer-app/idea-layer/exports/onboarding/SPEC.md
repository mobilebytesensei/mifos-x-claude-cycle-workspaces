<!--
generated_by: /idea-feature-export-spec
generated_at: 2026-12-07T22:45:00Z
feature_id: onboarding
generated_from_feature_version: "2.0"
generated_from_contract_version: "—"
prior_version: "2026-12-07T11:00:00Z"
sources:
  - screens/onboarding/docs.yaml
  - screens/onboarding/ui.yaml
  - screens/onboarding/api.yaml
  - screens/onboarding/flow.yaml
  - screens/onboarding/data-flow.yaml
  - screens/onboarding/demo-data.yaml
  - screens/onboarding/tests.yaml
  - _strings/strings.yaml (screens.onboarding.*)
  - components.yaml (lottie_hero, stepper, permission_row, badge_row)
  - design-system/design-tokens.yaml
  - design-system/app-shell.yaml
  - mockups/onboarding/stitch/MANIFEST.yaml (v2, 18 screens, edit 2026-12-07T22:35 — logo removed)
  - mockups/onboarding/heroes/*.gen.yaml + lottie/*.json
  - REQUIREMENTS.md (FR-ONB-01..10, NFR-ONB-01, FR-SET-PRIV-01)
design_tier_consumed: stitch          # RULE-UI-SOURCE-001 US9 — Stitch project 7827654798820675169
regen_reason: "2026-12-07 implementation + on-device review: permissions through Calf (not core/platform PermissionRequester), core/ui AppLottieHero, ViewModel actions as built (PermissionChanged / Previous / DismissSaveError, screen callbacks instead of events), no logo over the hero (Stitch edited to match), compact hero scrolls with the content, wide privacy buttons in their own equal-width row"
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
intro hero is the Stitch key frame with a calm Lottie overlay (Compottie, via core/ui `AppLottieHero`), static
under reduce motion. No logo is drawn over the hero; on phones the hero scrolls with the text.

| | |
|---|---|
| Feature id | `onboarding` |
| Module | `feature/onboarding` (fork module) |
| Route | `OnboardingRoute` (no params) — the `RootNavState.ShowOnboarding` destination |
| Bottom nav | **no** — full screen, no top bar, no drawer, no FAB (`ui.yaml#shell`) |
| Business logic | `composite` — `local_only_prefs`, `OFFLINE_LOCAL_ONLY`; no network; permissions via Calf (`calf-permissions`) |
| Version | 2.0 (D1 redesign, MIFOSAC-857) |

## Decisions (docs.yaml)

| id | decision |
|---|---|
| per-platform-page-sets | platform (android/ios → Mobile, desktop → Desktop, js/wasmJs → Web) decides the page set; window width decides only the layout. Mobile: Offline, Planned, Capture, Role, Permissions, Privacy. Desktop: DeskGlance, DeskApprove, DeskOffline, Privacy. Web: WebBrowser, WebRole, WebApp, Privacy |
| permissions-just-in-time-never-blocking | Before you start: one row per permission with its own Allow (one system dialog at a time); Continue / Not now always move on; refusal shows how to enable later (Settings button for DeniedPermanently); onboarding stores nothing about permissions; Skip passes this page too. Desktop: notifications row only; web: none |
| permissions-through-calf | the screen owns Calf `PermissionState`s (FineLocation, Camera, Notification): Allow → `launchPermissionRequest()`, Settings → `openAppSettings()`; live status reported to the ViewModel as `PermissionChanged`. Mapping: Granted → Granted; Denied before asking → NotAsked; Denied + rationale → Denied; Denied without rationale after asking → DeniedPermanently |
| web-install-step | Google Play badge → `AppOrgLinks["play_store"]`, App Store → `AppOrgLinks["app_store"]` (new tab; fallback text button or hidden when unset); QR of `AppOrgLinks["product"]` with "Scan to install" |
| one-character-lottie-heroes | Stitch key frame + transparent Lottie overlay (`files/onboarding/{page}.json`) drawn by core/ui `AppLottieHero`, playing while the app is resumed; reduce motion → key frame only; privacy hero static |
| shown-once-before-signin | either privacy button → `setFirstTimeState(false)` → RootNav resolves to Auth; sign-out never resets it |
| consent-off-until-chosen | both switches start OFF in memory; Allow saves both ON; Continue saves as shown; leaving without either saves nothing |
| consent-allow-or-continue-without | two EQUALLY VISIBLE buttons; compact stacked full-width (Allow above); wide: their own equal-width row above Back (Continue left of Allow) |
| privacy-copy-2026-12-07 | title "Your privacy", lead "Choose what this app may share to help improve it. You can change this any time." (approved Stitch); switch descriptions keep the shipped, more specific wording |
| agreement-line-terms-and-privacy | ONE `Text` tagged `onboarding_agreement` with inline `LinkAnnotation` spans (Terms & Conditions → `AppOrgLinks["terms"]`, Privacy Policy → `AppPrivacyConfig.PRIVACY_POLICY_URL`, both in-app) |
| layout-compact-and-wide | compact: full-bleed hero from behind the status bar (~57% intro / ~30% permissions+privacy) with Skip top-end; hero + text are ONE scroll area; dots + 56dp full-width button pinned 24dp from the bottom. medium: same, centred at 560dp. expanded (≥840dp): hero panel ~55% left, content right vertically centred — stepper, headline, body; "Powered by Mifos Initiative" bottom-start (compact: under the button); Back / Next bottom-end |
| shared-axis-page-transition | `KptSharedAxis` forward/back (`durationLong1`); Skip, stepper, bottom bar never slide; button crossfade (`durationMedium1`); reduce motion → crossfade |
| skip-lands-on-privacy | Skip from any intro page → privacy (passes Before you start on mobile) |
| no-logo-over-hero | no logo or institution name over the hero on any page or layout (supersedes institution-branding, 2026-12-07 on-device review) |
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
| compact < 600dp | one scroll area: **hero** (full-bleed, `ContentScale.Crop`; intro heroes bottom-anchored, permissions/privacy top-anchored; height ~57% intro / ~30% small hero) then **content** (24dp padding) · `skip` top-end over the hero (fixed) · **bottom bar** (fixed; dots, then the page's buttons) |
| medium 600–839dp | the compact column centred at 560dp max width |
| expanded ≥ 840dp | **hero panel** left ~55%, full height, centred crop · **content panel** right, vertically centred: Skip at top end, stepper, title, body, extra rows · footer: `powered_by` start, Back + Next/Get started end; privacy: Continue + Allow in their own equal-width row above |

Motion: page content shared-axis X (450ms); Lottie overlay plays while the app is resumed, pauses in background;
reduce motion → static key frame and crossfade page changes.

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
| hero | `onboarding_hero` | intro + desk + web pages | core/ui `AppLottieHero`: key frame `Res.drawable.onboarding_{page}_hero` (WebP) + overlay `files/onboarding/{lottie}.json`; decorative |
| hero_small | `onboarding_hero_small` | permissions, privacy | small hero (~30% compact), top-anchored crop; privacy hero static |
| skip | `onboarding_skip` | all intro/step pages | "Skip" on a surface pill → privacy |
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
| powered_by | `onboarding_powered_by` | every page, every width (compact: last line of the bottom bar; expanded: footer start) — fixed, never from app-profile | "Powered by Mifos Initiative" |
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

- **State**: OnboardingState — platform: OnboardingPlatform, pageIndex: Int, permissions: Map<OnboardingPermission, OnboardingPermissionStatus>, analytics: Boolean, crashReports: Boolean, saving: Boolean, saveFailed: Boolean
- **Defaults**: platform = `currentOnboardingPlatform` (expect/actual) · pageIndex = 0 · permissions = empty (NotAsked) · analytics = false · crashReports = false · saving = false · saveFailed = false
- **Derived**: pages = `pagesFor(platform)` · page = `pages[pageIndex]` · anyShared = `analytics || crashReports` (Continue label) · isLastIntro = page is not Permissions/Privacy and the next page is (Get started label)
- **ScreenState**: OnboardingPage — Offline, Planned, Capture, Role, Permissions, DeskGlance, DeskApprove, DeskOffline, WebBrowser, WebRole, WebApp, Privacy
- **OnboardingPermissionStatus**: NotAsked, Granted, Denied, DeniedPermanently
- **Errors**: OnboardingError — LocalWriteFailed (retry=true, `screens.onboarding.save_failed`)
- **Events**: none — links and navigation are `OnboardingCallbacks` on the screen
- **Actions**: Next · Previous · Skip · PermissionChanged(permission, status) · PermissionsDone · SetAnalytics(granted) · SetCrashReports(granted) · AllowAll · ContinueWithChoices · DismissSaveError
- **DI**: UserDataRepository · OnboardingPlatform (`currentOnboardingPlatform`)

| vm_action | mutation / effect | error handling |
|---|---|---|
| Next | pageIndex + 1 within the platform set | AlreadyOnLastPage → no-op |
| Previous | pageIndex − 1, never below 0; first page → system back, nothing saved | FirstPage → system closes app |
| Skip / PermissionsDone | pageIndex = Privacy | never blocked; nothing about permissions stored |
| PermissionChanged | permissions[permission] = status (reported by the screen's Calf state, incl. on resume) | Denied → perm_denied; DeniedPermanently → + Settings button |
| SetAnalytics / SetCrashReports | in memory | disabled while saving |
| AllowAll | both true; saving → `setAnalyticsConsent(true)` → `setCrashReportingConsent(true)` → `setFirstTimeState(false)` LAST | LocalWriteFailed → saveFailed, `setFirstTimeState` not called; second tap while saving ignored |
| ContinueWithChoices | saving → `setAnalyticsConsent(analytics)` → `setCrashReportingConsent(crashReports)` → `setFirstTimeState(false)` LAST | LocalWriteFailed → saveFailed, `setFirstTimeState` not called |
| DismissSaveError | saveFailed = false | — |

| Screen callback | Trigger | Does |
|---|---|---|
| onRequestPermission | Allow on a permission row | Calf `launchPermissionRequest()` |
| onOpenAppSettings | Settings on a refused row | Calf `openAppSettings()` |
| onOpenServerConfig | Connect to your Mifos instance | navigate to ServerConfigRoute |
| onOpenTerms / onOpenPrivacyPolicy | agreement link spans | `UrlLauncher.launchInApp(...)` |
| onOpenUrl | store badges (web) | `UrlLauncher.launchInBrowser(url)` |

## Capabilities

### key-value-preferences

`multiplatform-settings` 1.3.0 via `core/datastore` / `UserDataRepository` — the three consent writes, `setFirstTimeState(false)` LAST. Error: `LocalWriteFailed`.

### runtime-permission

Calf `calf-permissions` 0.12.0 — `rememberPermissionState(Permission.FineLocation | Camera | Notification)`, status `Granted | Denied(shouldShowRationale)`, `launchPermissionRequest()`, `openAppSettings()`. Real requests on Android and iOS (Info.plist carries the camera and location reasons); desktop reports Granted. Errors: `PermissionDenied`, `PermissionDeniedPermanently`.

### open-url

`cmp-open-url` 3.5.34 via `UrlLauncher` — `launchInApp` for Terms / Privacy Policy; `launchInBrowser` (new tab) for store badges. Error: `NoBrowserAvailable`.

### lottie-animation

core/ui `AppLottieHero` over Compottie 2.4.0 — key-frame painter, then `rememberLottieComposition(JsonString(Res.readBytes("files/onboarding/{page}.json")))` + `rememberLottiePainter(iterations = Compottie.IterateForever, isPlaying = lifecycle ≥ RESUMED)` with the same `ContentScale.Crop` + alignment. No overlay under reduce motion or while loading. Error: `LottieParseFailed` → key frame only.

### qr-code

`qrose` 1.1.2 (catalog `qrose`) — `rememberQrCodePainter(AppOrgLinks["product"])` (web step 3 only).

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

Services: `UserDataRepository` · `UrlLauncher` · Calf `PermissionState` · shared entity `UserData`.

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
| allow_get_started saved | all three writes succeed | signin (replace_root); both ON | stay, save_failed_text | `OnboardingViewModel` AllowAll |
| continue_choices saved | all three writes succeed | signin (replace_root); as shown | stay, save_failed_text | `OnboardingViewModel` ContinueWithChoices |
| connect_instance_link | tapped on privacy | serverConfig (push) | — | `OnboardingCallbacks.onOpenServerConfig` |
| system back on the first page | pageIndex == 0 | exit app, nothing saved | previous page | `NavigationBackHandler` → Previous |

## Design (Stitch, consumed per state)

18 approved screens, Stitch project 7827654798820675169 (`mockups/onboarding/stitch/MANIFEST.yaml` v2): mobile
01–05 + 12 (+ choice_on, save_failed), desktop 06–08 (+ notifications granted / denied) + 12--desktop, web 09–11
+ 12--web. Mobile screens are responsive (md: 560dp column; lg: split layout), checked at 412px and 1440px. All
18 edited in Stitch on 2026-12-07 to drop the top-left logo (MANIFEST `edit_history`). Visual system: one
character — a woman field officer in an indigo saree with a phone and shoulder bag — warm flat editorial art in
indigo #4338CA, amber and emerald on soft tonal backgrounds; Outfit type. Hero key frames
`mockups/onboarding/heroes/*.webp` (12) and overlays `mockups/onboarding/lottie/*.json` (11), each with a
`.gen.yaml` sidecar (crop, timing, licence).

## Testing

`tests.yaml` — 37 scenarios (14 high · 19 medium · 4 low). Implemented as `OnboardingViewModelTest` (12: page set
per platform, paging, skip, permission state, AllowAll / ContinueWithChoices write order, LocalWriteFailed),
`OnboardingScreenUiTest` (12: testTags per page, both switches OFF, permission row states, stepper/dots by width,
both finishing buttons visible), Roborazzi goldens for 20 previews (mobile, desktop, web). Verified on an Android
device 2026-12-07 (fresh install, md5-matched APK): paging, real location / camera / notification dialogs,
privacy page, scroll-together hero.

| ID | Scenario | Priority |
|---|---|---|
| intro_offline_fresh_install_opens_onboarding | fresh install opens page 1 "Work anywhere, even offline", hero ~57%, "Page 1 of 6" | high |
| intro_offline_next_through_mobile_set | Next ×3 then Get started reaches Before you start | high |
| intro_offline_skip_lands_on_privacy | Skip from page 2 → privacy; no permission dialog; switches OFF | high |
| intro_planned_back_and_swipe | back / swipe match Next / back; nothing saved | medium |
| intro_offline_layout_no_empty_band | hero behind status bar; hero scrolls with the text; bottom bar pinned | medium |
| intro_offline_powered_by_on_every_page | 'Powered by Mifos Initiative' on every page at every width, fixed | high |
| intro_offline_hero_lottie_plays_and_pauses | overlay plays while resumed; pauses in background | medium |
| intro_offline_reduce_motion_static | reduce motion → key frame, crossfade | medium |
| intro_offline_page_transition_shared_axis | shared-axis X; Skip, stepper and bottom bar do not move | low |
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
| web_app_store_badges_and_qr | Play badge opens listing in new tab; App Store fallback; QR encodes product page | medium |
| privacy_page_last_on_every_platform | privacy last on all platforms; both OFF; agreement line | high |
| privacy_allow_get_started_saves_both_on | both stored true; `setFirstTimeState` last; sign-in | high |
| privacy_finishing_buttons_visible_without_scroll | 360×640: buttons visible without scroll | high |
| privacy_wide_buttons_side_by_side | expanded: equal-width button row above Back, stepper last step | medium |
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
| App Store link | no iOS listing yet; `app-profile/app.yaml#org.links.app_store` unset | App Store fallback button; follow-up `app-store-link` |
| App Store badge art | Apple's badge host unreachable on 2026-12-07 | `store_badges_art.gen.yaml#files.app_store: pending` |
| Character-level motion | key frames are flat Stitch rasters, so overlays animate accents, not the character's own parts | full vector rework stays under MIFOSAC-831 |
| tests.yaml wording | two scenario steps still mention the removed logo row | regenerate tests.yaml (`/idea-test-generate onboarding`) |
