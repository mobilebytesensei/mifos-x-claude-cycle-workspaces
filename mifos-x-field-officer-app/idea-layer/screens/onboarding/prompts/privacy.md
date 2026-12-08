---
ui_yaml_sha: bd1cb67b9c9fc6e7dea0995692a1b48842620049a806bc5b7d6391eb424638f4
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: cf3f02aa11887dd22b75c9984332bc655f1dbf311494e7515f2c2caf07991b58

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: onboarding_step

feature: onboarding
state: privacy
state_visibility: privacy

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# onboarding — privacy state

> Auto-generated from screens/onboarding/ui.yaml @ SHA ba2634bc6c1d7e1c
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> This app has NO navigation chrome: no bottom navigation bar, no top app bar, no tabs, no drawer, no FAB. DO NOT invent any. Render ONLY the composition below on a single full-bleed surface.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: onboarding_step

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## Composition (top → bottom)
1. **pager** (#pager)
2. **lottie_hero** (#hero_small)
3. **stepper** (#stepper) — visible_at: ["expanded"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)
4. **page_indicator** (#page_indicator) — visible_at: ["compact", "medium"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
5. **text_button** (#back) — label: "Back", visible_at: ["expanded"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any), on_click: { action: previous_page }
6. **text** (#powered_by) — text: "Powered by Mifos Initiative", visible_at: ["compact", "medium", "expanded"] (render EXACTLY these 3, in this order — do not rename, reword, add or drop any)
7. **text** (#privacy_title) — text: "Your privacy"
8. **text** (#privacy_lead) — text: "Choose what this app may share to help improve it. You can change this any time."
9. **switch** (#analytics_switch) — label: "Share usage analytics", on_click: { action: toggle_analytics }
10. **switch** (#crash_reports_switch) — label: "Send crash reports", on_click: { action: toggle_crash_reports }
11. **text** (#no_client_data_note) — text: "Nothing about your clients, loans or savings is ever sent."
12. **annotated_text** (#agreement_text) — text: "By using our service you accept our %1$s and %2$s.", args: ["Terms & Conditions", "Privacy Policy"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
13. **text** (#settings_later_note) — text: "You can change this later in Settings."
14. **link** (#connect_instance_link) — label: "Connect to your Mifos instance", on_click: { action: open_server_config, target: serverconfig }
15. **button** (#allow_get_started) — label: "Allow and get started", on_click: { action: allow_all_and_finish, target: signin }
16. **outlined_button** (#continue_choices) — on_click: { action: continue_with_choices, target: signin }
17. **text** (#save_failed_text) — text: "Couldn't save your choices. Try again.", visible_when: conditional (save_failed) — hide unless this state's demo data shows it

## Visual assets (draw each in its place — RULE-SCREEN-VISUAL-ASSETS-001)
- **illustration** (#onboarding_privacy_hero, hero) — The officer holding her phone showing two simple switches, beside a closed padlock and a shield, village background; no client names or numbers anywhere.

## State-specific behavior
- Custom state "Privacy" — render per the composition below.

## Content source manifest
- (no demo collections bound for this state)

## Components (vocabulary used in this prompt)
- annotated_text
- button
- link
- lottie_hero
- outlined_button
- page_indicator
- pager
- stepper
- switch
- text
- text_button

## Shell (app-shell resolved for this state)
- This app declares NO bottom navigation, NO top app bar, NO tabs and NO drawer.
- The screen is a single full-bleed surface. Render NO app chrome whatsoever.

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist (MANDATORY)

Before returning the rendered mockup, verify ALL of these are true. If any fails, FIX the output and re-render.

- [ ] **Per-state shape:** render ONLY the "privacy" state. Do not blend states.
- [ ] **Realistic content:** every label and figure realistic and of the same kind and magnitude as the samples; exact values may differ. No lorem, no numbered placeholders, no empty strings.
- [ ] **Token fidelity:** colors and spacing by design-system name. No invented hex, no invented size literals.
- [ ] **Component vocabulary:** every component maps to a named design-system component. Nothing off-system.
- [ ] **Archetype honored:** layout follows the "onboarding_step" skeleton; composition order top to bottom.
- [ ] **App-shell parity:** nav / app bar / FAB match the resolved shell exactly, or are absent. Never partial.
- [ ] **Every affordance leads somewhere:** anything that looks interactive resolves to a real destination. Nothing decorative-but-clickable.
- [ ] **No em-dashes:** zero em-dash characters in copy you write, <title> included. Use a colon, comma or full stop. Quoted copy from this prompt is reproduced verbatim, punctuation included.
- [ ] **One shape system:** at most THREE distinct corner radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** compact is single-column; Tailwind md: gives a two-column / list-detail medium layout and lg: a capped multi-column expanded layout. No fixed-width root, no phone-width max-w cap.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
