# appLock — template port plan (resumable implementation handoff)

Promote the mifos-x-field-officer-app `feature/applock` (approved, device-verified D3 Stitch design) into
kmp-project-template as a **fork-owned `feature/applock` starter** wired to the **template-managed
`core-base/security` SecureVault** (KMPPT-106). White-label from app-profile; no-account fallback for the
login-less template demo. Source of truth: the 5 authored specs in this directory (ui/flow/api/docs/tests.yaml).

## Module split (RESOLVED — respects the template's "features never touch core-base" rule)

- **core-base/security** (template-managed, EXISTS): `SecureVault`, `SecurityPolicy`, `BiometricAuthenticator`,
  `SecureAuthManager`, `SessionManager`, `SecurityGate`. Consume; never duplicate. `cmp-navigation` is the only
  app-shell allowed to depend on it directly; features go through a `core/` seam.
- **core/model/applock** (template-managed): `AutoLockTimer`, `AppLockPolicy`, `AppLockSettings`. **DONE.**
  (Dropped field-officer's `PasscodeRecord` — SecureVault owns the stored passcode.)
- **core/datastore/applock** (template-managed): `AppLockStore` / `SettingsAppLockStore` — only `autoLock` +
  `passcodeLength` (non-secret). **DONE.** SecureVault owns hash/attempts/biometric.
- **core/data/applock** (template-managed SEAM over core-base/security — add `implementation(projects.coreBase.security)`
  to `core/data/build.gradle.kts`): the adapter the feature talks to. TODO:
  - `PasscodeCheck` = Correct | Wrong(attemptsLeft) | LockedOut
  - `AppLockController` over `SecureVault` + `AppLockStore` + `SecurityPolicy` + `BiometricAuthenticator`:
    - `settings: StateFlow<AppLockSettings>` = combine(vault.state, store.autoLock, store.passcodeLength):
      hasPasscode = state !is NoCredential; biometricEnabled/failedAttempts from VaultState.Locked/Unlocked.
    - `suspend setPasscode(d)` → `vault.setCredential(d)`; `store.setPasscodeLength(d.length)`
    - `suspend check(d): PasscodeCheck` → map `vault.unlock(d)`:
      `Unlocked`→Correct · `Wiped`→LockedOut · `LockedOut`→LockedOut ·
      `WrongCredential(attemptsBeforeWipe,_)` → failedCount = policy.wipeAfterFailedAttempts − attemptsBeforeWipe;
      if failedCount ≥ policy.lockAfterFailedAttempts → LockedOut, else Wrong(policy.lockAfterFailedAttempts − failedCount)
      (reproduces field-officer "3 attempts left" exactly; the 10-wipe is never reached because the controller
      resets/signs-out at 5).
    - `suspend enableBiometric(reason): Boolean` → `vault.enableBiometric(reason) is Sealed`
    - `suspend disableBiometric()` → `vault.disableBiometric()`
    - `suspend unlockBiometric(reason): BiometricOutcome` → map `vault.unlockWithBiometric`:
      `Unlocked`→Success · `Invalidated`→**EnrollmentChanged** (→ biometric_changed/passcode) ·
      `Cancelled`→Cancelled · `NotEnabled`→Unavailable · `Failed`→Rejected(→passcode)
    - `setAutoLock(timer, maxAllowed)` → `store.setAutoLock` if timer ≤ maxAllowed
    - `suspend reset()` → `vault.reset()` (no-account Forgot / 5th wrong)
    - `biometricAvailable()` / `enrollmentChanged()` / `rememberEnrollment()` → BiometricAuthenticator
    - `method: BiometricMethod` — **NEW**, template lacks it: add `BiometricMethod` enum + expect/actual
      `platformBiometricMethod()` (android fingerprint/face · ios FaceID/TouchID · macos TouchID · windows Hello ·
      web passkey) in core/data/applock (or core/platform). Field-officer source: `core/data/applock/BiometricUnlock.kt`.
  - `AppLockGate` — nav gate: `setupDone()` / `unlocked()` → emit to rootNav (SessionManager.startSession /
    RootNav state). Account sign-out via the fork's auth; no-account → `reset()` then setup. See field-officer
    `core/data/applock/{AppLockGate,SignOutNotice}.kt` — but drop the account/auth coupling behind an optional seam.
- **feature/applock** (FORK-OWNED, NEW module → add `include(":feature:applock")` to **settings.gradle.kts**, the
  template's own settings — NOT settings.local, this is template-owned). Depends on core/data, core/model, core/ui.
  Port the 11 UI files from field-officer `feature/applock/src/commonMain/.../ui/` + `di/` + `AppLockHost.kt` +
  `SecurityRoute.kt`, ADAPTING:
    - ViewModel: `repository.setPasscode/check` are now **suspend** → `viewModelScope.launch { }`; biometric via the
      controller's `unlockBiometric`/`enableBiometric` (no separate authenticate+enable).
    - No-account: avatar/account_line/switch_account hidden when officer empty; Forgot → controller.reset() → setup;
      5th wrong → reset()+setup (no account) or sign-out (fork account).
    - Account identity: behind an optional `AccountIdentityProvider` seam (null in the template demo).
- **core/ui** (template-managed): port `BrandBand.kt` + `PoweredByMifos.kt` → rename to white-label `PoweredBy`
  reading app-profile `identity.powered_by` (default AppOrg.NAME). Add `AppOrg.NAME` (core/model/config or core-base/ui;
  field-officer had it in core/model/config) + resources: `core_ui_brand_mark` (drawable, neutral), `core_ui_brand_hero`
  (drawable, neutral figure), `core_ui_brand_{cd_hero,mark}` + `core_ui_brand_fact_{offline,sync,secure}` strings.
    - app-profile: add `identity.powered_by` + syncForkConfig → BuildKonfig/AppInfo.poweredBy. Neutral default "App Toolkit".
- **cmp-navigation**: replace `cmp-navigation/applock/*` routing (AppLockNavigation/Screen/Settings) with a route into
  `feature/applock` (AppLockHost/SecurityRoute). Keep RootNav's VaultState gating. Deprecate/remove the 5 basic files.
- **strings**: port `feature/applock/.../composeResources/values/strings.xml` (de-brand; powered_by now app-profile).

## Build + verify (device-truth)
`ANDROID_HOME=~/Library/Android/sdk ./gradlew :feature:applock:compileKotlin... :cmp-android:installDemoDebug` →
drive all 10 states on the OnePlus (CPH2423) after `am force-stop`, APK md5 parity. Record Roborazzi goldens
(`:feature:applock:recordRoborazziDesktop`). Then `/idea-sync appLock` + `/idea-verify` + `/idea approve`.

## Phase 2 (field-officer, after this lands + KMPPT-106 syncs in)
Collapse field-officer's fork-local `core/data/applock/{PasscodeHasher,AppLockRepository,AppLockGate,BiometricUnlock}`
onto this shared `core/data/applock` + `core-base/security`; its `feature/applock` UI stays (it's the same starter).

## DEVICE-VERIFIED (OnePlus CPH2423, demoDebug, APK md5 parity held)
The full port is integrated and running on device:
- `app.yaml#security.app_lock_enabled: true` → `AppSecurityConfig.APP_LOCK_ENABLED` → `UserData.DEFAULT.isPasscodeEnabled`
  drives first-run → RootNav `UserLocked` → feature `AppLockScreen(Setup)` (NO user toggle; config-driven, per user).
- Verified states rendering on device (the field-officer Stitch design, in the template): set_passcode (Create + 4/6/8
  chips + pad + PoweredByMifos), confirm_passcode ("Enter it again"), confirm_mismatch ("Passcodes don't match" in AMBER
  error), and the Unlock/passcode_entry screen. Full flow: Create 2580 → Confirm → match → SecureVault.setCredential →
  unlock → Home; force-stop → relaunch → Locked → feature Unlock screen.
- Koin wiring (AppLockWiringModule in cmp-navigation): AppLockController over SecureVault + SettingsAppLockStore +
  AppLockGateImpl(SessionManager) + the feature AppLockModule. appLockDestination() renders the feature screen with
  mode from vault state. biometric method from feature/applock platformBiometricMethod() expect/actual.
- FIXED (no-account fallback — the field-officer code always had an account): LockColumns now hides avatar + account
  line + "Not {name}? Switch account" when the Officer is empty, and greets "Welcome back" (no dangling comma) via a
  new feature_applock_welcome_no_name string. (rebuild+reverify in progress.)

## Settings rewire + cleanup DONE + DEVICE-VERIFIED
- Settings › Security now opens the FEATURE's SecurityContent (ForkBackboneRegistry → navigateToSecurity /
  securityDestination). Device-verified: "Lock the app" auto-lock radios (Immediately/S5/S30/M1/M5), "Unlock with
  fingerprint or face" switch, "Change passcode".
- Change passcode device-verified: current 2580 → new 1234 → confirm → saved → back to Security; relaunch → unlock
  with 1234 → Home. Device passcode is now 1234.
- Dead basic applock removed: cmp-navigation/applock now holds ONLY AppLockGateImpl + AppLockRoute (feature nav) +
  AppLockWiringModule. Deleted the basic AppLockScreen / AppLockSettingsScreen / AppLockViewModel /
  AppLockSettingsViewModel; dropped their Koin viewModelOf + the AppLockSettingsRoute/appLockSettingsDestination.
- "All values dynamic": branding from app-profile (AppInfo/AppOrg + core_ui_brand_{mark,hero}), strings from resources,
  biometric method from the platform (expect/actual), attempt+lockout policy from SecurityPolicy (DI), enablement from
  app.yaml (app_lock_enabled). Nothing Mifos-specific hardcoded except the fixed PoweredByMifos credit (FR-BRAND-02).

## Remaining polish
- [x] Roborazzi goldens — 17 recorded (`:feature:applock:recordRoborazziDesktop` BUILD SUCCESSFUL),
      `feature/applock/src/desktopTest/resources/screenshots/applock/*.png`: every state + responsive
      (Medium/Expanded) variant. AppLockPreviewScreenshotTest.kt ported (auto-scans @Preview). The
      Locked golden renders the template brand band (Money Toolkit + Mifos Initiative + the FO art) +
      the account-aware "Welcome back, Irving" preview — the full account-aware design captured.
- [x] idea-layer coherence (ran the /idea-verify checks directly — the template's idea-plan.yaml is
      waiver-only / no `features[]`, so Phase 0's feature-list enumeration doesn't apply here; ran the
      cross-reference checks against appLock's files):
      - nav refs: `flow.yaml#navigates_to` → `[home, settings]` (the template's idea-layer screens).
        `signin` demoted to a FORK-ONLY comment (login-less template → set_passcode); the first-run
        entry_point repointed from a non-existent `onboarding` screen to `rootNav` (RootNavState.UserLocked).
      - strings: converted all 24 `{strings.screens.appLock.*}` / `{strings.shared.*}` tokens in ui.yaml
        to LITERAL labels — the template convention (its `_strings/strings.yaml` is deliberately empty:
        "the shipped Compose source binds its own copy via composeResources … do NOT hand-author keys").
        Values sourced from feature/applock/composeResources/values/strings.xml (the real, device-verified
        source). Zero tokens remain; no I18N_MISSING_ENTRY.
      - generated siblings (`data-flow.yaml`/`demo-data.yaml`): N/A — appLock is a local-only security
        gate (no API list responses / no remote data-flow), so there is nothing for /idea-sync to generate.
- (optional, not done) drive the institution auto-lock CEILING from app.yaml too (today
  `AppLockPolicy.MAX_AUTO_LOCK = M5` const). The enable flag already flows from app.yaml
  (`security.app_lock_enabled` → APP_LOCK_ENABLED → UserData.isPasscodeEnabled); the ceiling is the
  one remaining const. Low value — leave until a fork actually needs a shorter ceiling.

## Status
DONE + COMPILES (feature + core/data re-verified after the BiometricMethod move): `BiometricMethod` moved to
core/model/applock (so core/platform-tier code has no bad platform→data edge); `platformBiometricMethod()` expect in
feature/applock commonMain + 5 actuals (android FINGERPRINT · native FACE_ID · desktop TOUCH_ID · js/wasmJs PASSKEY).

APP-SHELL INTEGRATION — REMAINING (intricate; do carefully, don't rush — couples to the template's RootNav state machine):
  - cmp-navigation Koin module: `single { SettingsAppLockStore(get()) } bind AppLockStore`, `single { AppLockController(
    vault=get(), store=get(), policy=get(), method=platformBiometricMethod(), biometricAvailable={get<BiometricAuthenticator>()
    .isAvailable()}, enrollmentChanged={...}, rememberEnrollment={...}) }`, `single { <AppLockGate impl> }`, and ADD the
    feature `AppLockModule` to allModules (it is NOT auto-picked by GeneratedFeatureKoinBindings — this feature was added
    by hand, so register it explicitly).
  - AppLockGate impl (cmp-navigation): `unlocked()`/`setupDone()` → `SessionManager.startSession()` (the vault is already
    Unlocked → RootNavViewModel leaves UserLocked on its own); `restartSetup()` → `controller.removeCredential/reset`
    already ran → app lock off → content. NOTE: `VaultState.Locked` alone drives `RootNavState.UserLocked`
    (RootNavViewModel:66), so the normal enable→lock→unlock flow needs NO `isPasscodeEnabled` coupling.
  - RootNav rewire: `cmp-navigation/applock/AppLockNavigation.kt` `appLockDestination()` → render
    `kpt.feature.applock.ui.AppLockScreen(mode = LockMode.Unlock)` (+ Setup); Settings › Security row → the feature's
    `SecurityRoute`/`securityDestination` instead of the basic `AppLockSettingsRoute`. Leave the basic
    cmp-navigation/applock files unreferenced (remove in a follow-up) once the routes point at the feature.
  - DESIGN DECISION (opt-in app lock): the field-officer design assumes a MANDATORY passcode (always on); the template
    demo is OPT-IN (no passcode by default), so `SecurityContent` needs a "Lock with a passcode" enable toggle (shown when
    the vault is NoCredential) that routes to Setup/Create. This is a small template-only addition to SecurityContent +
    ui.yaml (a new `enable_app_lock` switch component). Without it, a no-passcode demo user can't turn the lock on.
  - build `:cmp-android:installDemoDebug` + device-verify (OnePlus, device-truth) + Roborazzi goldens.

DONE + COMPILES (`:feature:applock:compileCommonMainKotlinMetadata` BUILD SUCCESSFUL): the whole feature/applock
module — 11 UI files ported (AppLockScreen/LockColumns/PasscodePad/SecurityContent/AppLockState/AppLockTestTags/
AppLockPreviews) + ViewModel REWRITTEN (suspend AppLockController calls, optional AppLockAccount seam, no fork repos) +
di/AppLockModule (controller=get/gate=get/account=getOrNull) + SecurityRoute. AppLockHost DELETED (template SecurityGate
covers it). signing_out uses a local M3 SigningOutOverlay (no Lottie). AppIcons += BackspaceOutlined. settings.gradle.kts
+= include(":feature:applock"). core/data/applock/AppLockGate interface added.
NEXT (runtime wiring + nav, needed for device-verify): (1) core/data Koin module binding AppLockController (SecureVault,
SettingsAppLockStore, SecurityPolicy, method, biometric lambdas) + SettingsAppLockStore(Settings) ; (2) biometric-method
resolver in core/platform (fine source sets) → inject method ; (3) AppLockGate impl in cmp-navigation (RootNav /
SessionManager / VaultState) ; (4) register AppLockModule + the core/data applock module in KoinModules.allModules ;
(5) cmp-navigation rewire: show feature/applock AppLockScreen (not cmp-navigation/applock basic) + Settings›Security →
SecurityRoute ; (6) build :cmp-android:installDemoDebug + device-verify (OnePlus) ; (7) Roborazzi goldens.

DONE + COMPILES (brand layer `:core:ui:compileCommonMainKotlinMetadata` BUILD SUCCESSFUL): core/ui components
BrandBand + BrandPane + PoweredByMifos (ported from field-officer; read AppInfo + AppOrg which the template already has) ·
core/ui composeResources drawable/core_ui_brand_{hero,mark}.png (FIELD-OFFICER art, per user) + values/strings.xml
(core_ui_powered_by "Powered by Mifos Initiative" + brand facts + cd_hero) · AppIcons += CloudOffOutlined/SyncOutlined/
VerifiedUserOutlined/FingerprintOutlined/FaceOutlined/KeyOutlined (material-icons-extended, already a core/designsystem dep;
Check + ChevronRight already existed). NOTE: template has NO AppProgressIndicatorOverlay/Lottie → feature uses a simple
M3 scrim+CircularProgressIndicator for signing_out (not the Lottie overlay).

DONE + COMPILES (engine `:core:data:compileCommonMainKotlinMetadata` BUILD SUCCESSFUL): 5 idea specs · core/model/applock ·
core/datastore/applock (AppLockStore) · core/data/applock (AppLockController + PasscodeCheck + BiometricOutcome +
BiometricMethod enum; `method` is a ctor param resolved by core/platform at DI time, NOT expect/actual — core/data's
source split is only android/nonAndroid) · core/data now `implementation(projects.coreBase.security)`.
NEXT: core/data/applock AppLockGate (nav seam) · core/platform biometric-method resolver (fine source sets) + its DI ·
feature/applock module (`include(":feature:applock")` in settings.gradle.kts) + UI port (11 files, suspend ViewModel
rewrite, no-account) · core/ui BrandBand/BrandPane/PoweredBy + AppOrg + NEUTRAL brand image assets
(core_ui_brand_{mark,hero} — must be generated via /idea-feature-stitch-art or a placeholder) + fact strings ·
app-profile identity.powered_by · cmp-navigation rewire · strings · build + device-verify (OnePlus) · Roborazzi goldens.
