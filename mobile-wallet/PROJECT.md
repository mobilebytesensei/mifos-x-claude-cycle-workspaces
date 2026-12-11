# template_meta
# template_version: "2.84.0"
# template_path: "workspaces/mifos-x/mobile-wallet/PROJECT.md"
# last_modified: "2026-03-20"

# mobile-wallet - Project Configuration

> Mobile Wallet - Digital wallet app for payments, transfers, and financial services

---

## Project Info

| Field | Value |
|-------|-------|
| **Project Name** | mobile-wallet |
| **Workspace** | mifos-x |
| **Type** | kmp |
| **Subtype** | kmp-app |
| **Created** | 2026-02-25 |

---

## Project Idea

Mobile wallet for financial transactions - Digital wallet app for payments, transfers, and financial services including P2P transfers, bill payments, KYC verification, and account management.

---

## Targets

| Platform | Status |
|----------|:------:|
| Android | ✅ |
| iOS | ✅ |
| Desktop | ✅ |
| Web | ✅ |

---

## Live Deployments

| Target | URL |
|--------|-----|
| Web (demo) | https://mifos-pay-demo.pages.dev |
| Google Play | https://play.google.com/store/apps/details?id=org.mifospay |

> The web build is wired to the Fineract **demo** backend (demo credentials) — evaluation only, no real
> money or accounts. `mifos-pay-demo` (not `mifos-pay`) is a fresh Cloudflare Pages subdomain chosen to
> avoid the Safe-Browsing / phishing flags the old `mifos-pay.pages.dev` subdomain picked up; its
> `_worker.js` serves the same-origin `/cors` relay so Fineract API calls work in the browser. The CF
> Pages project name is sourced from `source/mobile-wallet/app-profile/platforms/web/web.yaml`.

---

## Backend Configuration

```yaml
backend:
  provider: fineract
  type: rest
  client: ktorfit
  secondary: supabase  # For config/instance management

# ═══════════════════════════════════════════════════════════════════════════════
# Release Configuration
# ═══════════════════════════════════════════════════════════════════════════════
release:
  strategy: kmp-fastlane
  predefined_template: kmp-fastlane
  release_type: beta
  shared_keys: secrets/shared_keys.env  # TODO: add your credentials here
  platforms:
    android:
      enabled: true
      track: production
      secrets: secrets/playStorePublishServiceCredentialsFile.json  # TODO: add your credentials here
      fastlane_lane: deployToPlayStore
    ios_testflight:
      enabled: true
      secrets: secrets/AuthKey.p8  # TODO: add your credentials here
      fastlane_lane: beta
      distribute: testflight
    ios_appstore:
      enabled: false
      secrets: secrets/AuthKey.p8  # TODO: add your credentials here
      fastlane_lane: release
      distribute: appstore
```

---

## Source Repository

| Field | Value |
|-------|-------|
| Upstream | [openMF/mifos-pay](https://github.com/openMF/mifos-pay) |
| Origin (Fork) | [therajanmaurya/mifos-pay](https://github.com/therajanmaurya/mifos-pay) |
| Path | source/mobile-wallet |
| Type | Git Submodule |

---

## Layer Status

| Layer | Status | Features/Items |
|-------|:------:|----------------|
| Plan | 🟢 Created | - |
| Design | 🟢 Created | 23 features |
| Server | 🟢 Created | 19 services |
| Client | 🟢 Created | 23 repositories |
| Feature | 🟢 Created | 55 screens, 41 ViewModels |
| Platform | 🟢 Created | 4 platforms |
| Testing | 🟢 Created | - |

---

## Quick Links

- [Design Specs](design-spec-layer/FEATURES_INDEX.md)
- [API Reference](server-layer/API_INDEX.md)
- [Client Services](client-layer/SERVICES_INDEX.md)
- [Feature Modules](feature-layer/MODULES_INDEX.md)
- [Current Work](CURRENT_WORK.md)

---

## Commands

```bash
# Session management
/session-start mobile-wallet
/session-end

# Gap analysis
/gap-analysis
/gap-planning design

# Implementation
/design [feature]
/implement [feature]
/verify
```
