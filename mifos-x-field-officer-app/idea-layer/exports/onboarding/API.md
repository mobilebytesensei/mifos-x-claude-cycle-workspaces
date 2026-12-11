<!--
generated_by: /idea-feature-export-spec
generated_at: 2026-12-07T23:05:00Z
feature_id: onboarding
generated_from_feature_version: "2.0"
prior_version: "2026-12-07T11:00:00Z"
sources:
  - screens/onboarding/api.yaml
  - screens/onboarding/data-flow.yaml
  - screens/onboarding/docs.yaml
regen_reason: "2026-12-07: permissions through Calf (calf-permissions) instead of core/platform PermissionRequester; store links open with UrlLauncher.launchInBrowser; App Store fallback when unset"
-->

# API — Onboarding

Pre-auth and local-only: no Fineract call, no DTO, no Fineract permission. Onboarding reads local config and the
device's permission state, asks for device permissions through Calf (`calf-permissions`), and writes three local
preferences when the officer taps either privacy button.

## Endpoints (0)

None — `api.yaml#endpoints: []`.

## Local reads

| id | Source | Value / use |
|---|---|---|
| privacy_policy_url | `AppPrivacyConfig.PRIVACY_POLICY_URL` | `https://mifos-products.pages.dev/mobile/field-officer/privacy/` |
| terms_url | `AppOrgLinks["terms"]` | `https://mifos-products.pages.dev/mobile/field-officer/terms/` |
| consent_defaults | `AppPrivacyConfig.ANALYTICS_ENABLED_BY_DEFAULT` / `CRASH_REPORTING_ENABLED_BY_DEFAULT` | both false — switches start OFF regardless |
| platform | `OnboardingPlatform` expect/actual (feature/onboarding) | Mobile (android, ios) · Desktop · Web (js, wasmJs) — picks the page set |
| permission_status | Calf `rememberPermissionState(Permission.FineLocation \| Camera \| Notification).status` | observed live (incl. on resume after app settings); Denied before asking = Not asked, Denied with rationale = Denied, Denied without rationale after asking = Denied permanently |
| store_links | `AppOrgLinks["play_store"]`, `AppOrgLinks["app_store"]`, `AppOrgLinks["product"]` | web step 3; App Store fallback while unset; QR encodes `product` |

## Platform calls (nothing persisted by onboarding — the OS keeps the answers)

| id | Target | Platforms | Result |
|---|---|---|---|
| request_permission | Calf `PermissionState.launchPermissionRequest()` | android, ios, desktop | status Granted / Denied(shouldShowRationale) |
| open_app_settings | Calf `PermissionState.openAppSettings()` | android, ios | app system settings |
| open_store_link | `UrlLauncher.launchInBrowser(url)` | web | listing in a new tab |

## Local writes (on Allow and get started or Continue, in this order)

| # | id | Target | Allow and get started | Continue | Applied / read by |
|---|---|---|---|---|---|
| 1 | analytics_consent | `UserDataRepository.setAnalyticsConsent(granted)` | `true` | switch value | `PrivacyConsentApplier` → `AnalyticsHelper.setCollectionEnabled` + `setConsent` |
| 2 | crash_reporting_consent | `UserDataRepository.setCrashReportingConsent(granted)` | `true` | switch value | `PrivacyConsentApplier` → `CrashReporter.setCollectionEnabled` |
| 3 | first_time_done | `UserDataRepository.setFirstTimeState(false)` | `false` | `false` | `RootNavViewModel` → `RootNavState.Auth`; written LAST |

## Failure

Any write throws → `OnboardingError.LocalWriteFailed` (`local_write_failed`): `saving = false`, `saveFailed = true`,
`save_failed_text` shows above the buttons, both buttons re-enabled, `setFirstTimeState(false)` not called.
A refused permission is not a failure — the row shows how to enable it later and Continue stays enabled.

## Persistence

`clearUserData` (sign-out) resets only session fields, so `firstTimeUser` and both consents survive sign-out.

## Open-URL

| id | URL constant | Mode |
|---|---|---|
| terms_link | `AppOrgLinks["terms"]` | in-app (`launchInApp`) |
| privacy_policy_link | `AppPrivacyConfig.PRIVACY_POLICY_URL` | in-app (`launchInApp`) |
| google_play_badge | `AppOrgLinks["play_store"]` | new tab (`launchInBrowser`) |
| app_store_badge | `AppOrgLinks["app_store"]` | new tab (`launchInBrowser`); fallback button while unset |

Error: `NoBrowserAvailable` — caught; the page stays unchanged.
