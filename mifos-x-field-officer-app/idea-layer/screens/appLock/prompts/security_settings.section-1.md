# appLock — security_settings state — section 1/3

> Composition fragment. Compose into the parent (security_settings.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **image** (#brand_band) — description: "logo + ' · ' (app-profile/app.yaml identity.app_name · org.name; never a tagline / store.subtitle), illustration at the end (compact band / medium banner / expanded start pane)"
2. **text** (#welcome_title) — title: "Welcome back, %1$s"
3. **text** (#account_line) — value: "%1$s · %2$s"
4. **button** (#unlock_button) — label: "Unlock with %1$s", on_click: { action: unlock_biometric }
5. **text_button** (#use_passcode_button) — label: "Use passcode instead", on_click: { action: show_passcode }
6. **link** (#switch_account_link) — label: "Not %1$s? Sign in with another account", on_click: { action: switch_account, target: signin }
7. **text** (#passcode_title) — title: "Create a passcode"
8. **text** (#passcode_message) — value: "You'll use it to unlock the app on this device."
9. **indicator** (#passcode_dots) — description: "4 dots, filled per digit; shake + clear on mismatch or a wrong passcode; contentDescription announces ' of 4 entered', never the digits"
10. **keypad** (#number_pad) — on_click: { action: passcode_key }
11. **text_button** (#forgot_passcode_link) — label: "Forgot passcode?", on_click: { action: forgot_passcode, target: signin }
12. **text** (#biometric_offer_title) — title: "Unlock with %1$s?"
