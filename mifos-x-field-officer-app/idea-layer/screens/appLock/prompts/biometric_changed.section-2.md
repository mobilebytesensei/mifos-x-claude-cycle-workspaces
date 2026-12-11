# appLock — biometric_changed state — section 2/3

> Composition fragment. Compose into the parent (biometric_changed.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
13. **text_button** (#forgot_passcode_link) — label: "Forgot passcode?", on_click: { action: forgot_passcode, target: signin }
14. **text** (#biometric_offer_title) — title: "Unlock with %1$s?"
15. **text** (#biometric_offer_body) — value: "Faster than typing your passcode. The passcode still works, and you can turn this off in Settings."
16. **button** (#turn_on_biometric_button) — label: "Turn on", on_click: { action: enable_biometric, target: home }
17. **text_button** (#not_now_button) — label: "Not now", on_click: { action: skip_biometric, target: home }
18. **inline_banner** (#biometric_changed_notice) — value: "Your device's fingerprint or face settings changed. Enter your passcode to continue."
19. **radio_list** (#autolock_list) — items: [Immediately, After 5 seconds, After 30 seconds, After 1 minute, After 5 minutes] (render EXACTLY these, in this order — do not rename, add, or drop any)
20. **text** (#policy_note) — value: "Your organization sets the longest time allowed, so longer options aren't available."
21. **switch** (#biometric_switch) — label: "Unlock with fingerprint or face"
22. **list_item** (#change_passcode_row) — label: "Change passcode", on_click: { action: change_passcode }
