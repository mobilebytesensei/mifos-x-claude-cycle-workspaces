---
ui_yaml_sha: 06e767a7d61cc4a6069229e17c056ba810d33b1a9a46ae5d22e53a52c393c20f
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 4a966c5d280cf868b1fca97e3c66b4b3d00d04a71ae562403c63edb9b218425c

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: detail_screen

feature: appLock
state: biometric_offer
state_visibility: biometric_offer

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# appLock — biometric_offer state

> Auto-generated from screens/appLock/ui.yaml @ SHA f7d2a17275073282
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> Brand: "Security" — use this EXACT string for any header, app-bar, or splash title; do not invent alternate app names.
> This screen has NO bottom navigation bar, no tabs, no drawer, no FAB. Its ONLY app chrome is the top app bar described in ## Shell. DO NOT invent any other chrome.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: detail_screen

## Visual treatment (professional design brief — honor this hierarchy)
- Lead with a prominent SUMMARY HEADER carrying the entity's headline value/status (hero or large title block).
- Below it, grouped DETAIL cards of label→value rows (tabular-mono values), then primary/secondary ACTION buttons, then any related lists.
- Clear hierarchy, elevated cards, generous spacing; numerics tabular-mono.

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## Composition (top → bottom)
1. **image** (#brand_band) — description: "logo + ' · ' (app-profile/app.yaml identity.app_name · org.name; never a tagline / store.subtitle), illustration at the end (compact band / medium banner / expanded start pane)"
2. **text** (#powered_by) — text: "Powered by Mifos Initiative"
3. **text** (#welcome_title) — title: "Welcome back, %1$s"
4. **text** (#account_line) — value: "%1$s · %2$s"
5. **button** (#unlock_button) — label: "Unlock with %1$s", on_click: { action: unlock_biometric }
6. **text_button** (#use_passcode_button) — label: "Use passcode instead", on_click: { action: show_passcode }
7. **link** (#switch_account_link) — label: "Not %1$s? Sign in with another account", on_click: { action: switch_account, target: signin }
8. **text** (#passcode_title) — title: "Create a passcode"
9. **text** (#passcode_message) — value: "You'll use it to unlock the app on this device."
10. **indicator** (#passcode_dots) — description: "4 dots, filled per digit; shake + clear on mismatch or a wrong passcode; contentDescription announces ' of 4 entered', never the digits"
11. **keypad** (#number_pad) — on_click: { action: passcode_key }
12. **text_button** (#forgot_passcode_link) — label: "Forgot passcode?", on_click: { action: forgot_passcode, target: signin }
13. **text** (#biometric_offer_title) — title: "Unlock with %1$s?"
14. **text** (#biometric_offer_body) — value: "Faster than typing your passcode. The passcode still works, and you can turn this off in Settings."
15. **button** (#turn_on_biometric_button) — label: "Turn on", on_click: { action: enable_biometric, target: home }
16. **text_button** (#not_now_button) — label: "Not now", on_click: { action: skip_biometric, target: home }
17. **inline_banner** (#biometric_changed_notice) — value: "Your device's fingerprint or face settings changed. Enter your passcode to continue."
18. **radio_list** (#autolock_list) — items: [Immediately, After 5 seconds, After 30 seconds, After 1 minute, After 5 minutes] (render EXACTLY these, in this order — do not rename, add, or drop any)
19. **text** (#policy_note) — value: "Your organization sets the longest time allowed, so longer options aren't available."
20. **switch** (#biometric_switch) — label: "Unlock with fingerprint or face"
21. **list_item** (#change_passcode_row) — label: "Change passcode", on_click: { action: change_passcode }
22. **progress_overlay** (#progress_overlay) — renders_states: ["signing_out"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)

## Visual assets (draw each in its place — RULE-SCREEN-VISUAL-ASSETS-001)
- **illustration** (#applock_band_hero, hero) — The D1 field officer (indigo saree, amber border, shoulder bag) holding her phone — the same character as Sign in and Get ready; transparent background on the indigo tonal band

## State-specific behavior
- Custom state "Biometric Offer" — render per the composition below.

## Content source manifest
- UserData: render these EXACT figures, invent none
- platform = android
- title = Unlock with fingerprint?

## Components (vocabulary used in this prompt)
- button
- image
- indicator
- inline_banner
- keypad
- link
- list_item
- progress_overlay
- radio_list
- switch
- text
- text_button

## Shell (app-shell resolved for this state)
- This screen shows NO bottom navigation, NO tabs and NO drawer.
- Top app bar: SHOWN. Render it as the screen's header row above the composition.
- Render NO other app chrome.

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist (MANDATORY)

Before returning the rendered mockup, verify ALL of these are true. If any fails, FIX the output and re-render.

- [ ] **Per-state shape:** the render shows ONLY this state ("biometric_offer"). Do not blend multiple states into one mockup.
- [ ] **Realistic content:** every text label and data point is realistic, believable, and consistent with the ILLUSTRATIVE sample content above (this project's own domain). Figures may differ from the samples as long as they are realistic and of the same kind/magnitude — verbatim reproduction is NOT required. NO lorem, NO generic numbered placeholders, NO empty strings.
- [ ] **Token fidelity:** colors come from the uploaded design system (primary/secondary/surface/etc.) by name; spacing comes from declared scale tokens. No invented hex codes, no invented size literals.
- [ ] **Component vocabulary:** every component in the render maps to a named design-system component (Card, FAB, BottomBar, etc.) — no invented or off-system components.
- [ ] **Archetype honored:** the layout follows the "detail_screen" archetype skeleton — composition order top → bottom matches the Composition section.
- [ ] **App-shell parity:** if a bottom nav, top app bar, or FAB appears in the render, it matches the resolved shell from the app-shell config. Shell elements are either present-and-consistent OR absent — never partial.
- [ ] **Every affordance leads somewhere:** each button, link, tab and card that LOOKS interactive resolves to a real destination — a route in this project or a section on this page. Nothing is decorative-but-clickable, and nothing points at a page that does not exist.
- [ ] **No em-dashes:** copy you write contains NO em-dash character. Use a colon, a comma, or a full stop instead — including inside <title>, headings, and any separator between a page name and the brand name. Copy quoted in this prompt is reproduced VERBATIM, punctuation included; never reword declared text to satisfy this check.
- [ ] **One shape system:** corner radii come from at most THREE distinct values across the whole render. Do not mix many radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** design the compact phone layout first, then widen it — Tailwind md: (medium) turns it into two columns or list-detail as the screen spec's tablet layout describes, lg: (expanded) caps content width and adds columns. No fixed-width root and no phone-width max-w cap; a single stacked column at every width is a fail.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
