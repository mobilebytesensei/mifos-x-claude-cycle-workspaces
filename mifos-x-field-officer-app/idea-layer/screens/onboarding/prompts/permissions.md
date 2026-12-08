---
ui_yaml_sha: bd1cb67b9c9fc6e7dea0995692a1b48842620049a806bc5b7d6391eb424638f4
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 6b868603f5277a5b9039ee904dc702eff5d1891fe33c6f40160568e746c30f94

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: onboarding_step

feature: onboarding
state: permissions
state_visibility: permissions

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# onboarding — permissions state

> Auto-generated from screens/onboarding/ui.yaml @ SHA 666a8c4fe47882da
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
3. **page_indicator** (#page_indicator) — visible_at: ["compact", "medium"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
4. **text** (#permissions_title) — text: "Before you start"
5. **permission_row** (#permission_location) — label: "Location", icon: "location_on", on_click: { action: request_location }
6. **permission_row** (#permission_camera) — label: "Camera", icon: "photo_camera", on_click: { action: request_camera }
7. **permission_row** (#permission_notifications) — label: "Notifications", icon: "notifications", on_click: { action: request_notifications }
8. **text** (#permission_denied_text) — text: "Not allowed. You can turn this on later in Settings.", visible_when: conditional (the row's permission answer is Denied or DeniedPermanently) — hide unless this state's demo data shows it
9. **text_button** (#open_settings_link) — label: "Settings", visible_when: conditional (the row's permission answer is DeniedPermanently (mobile) or) — hide unless this state's demo data shows it, on_click: { action: open_app_settings }
10. **text** (#permissions_later_note) — text: "You can change these later in Settings."
11. **button** (#permissions_continue) — label: "Continue", on_click: { action: permissions_done }
12. **text_button** (#permissions_not_now) — label: "Not now", on_click: { action: permissions_done }
13. **text** (#powered_by) — text: "Powered by Mifos Initiative", visible_at: ["compact", "medium", "expanded"] (render EXACTLY these 3, in this order — do not rename, reword, add or drop any)

## Visual assets (draw each in its place — RULE-SCREEN-VISUAL-ASSETS-001)
- **animation** (#onboarding_permissions_hero, hero) — The officer with her phone; three Allow chips morph into checks.

## State-specific behavior
- Custom state "Permissions" — render per the composition below.

## Content source manifest
- (no demo collections bound for this state)

## Components (vocabulary used in this prompt)
- button
- lottie_hero
- page_indicator
- pager
- permission_row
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

- [ ] **Per-state shape:** render ONLY the "permissions" state. Do not blend states.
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
