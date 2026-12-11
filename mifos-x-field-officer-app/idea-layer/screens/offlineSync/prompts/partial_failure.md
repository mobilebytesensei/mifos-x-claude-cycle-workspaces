---
ui_yaml_sha: cf90376515e94a70ea940783898db157853263e9b3db00c3383773923275cbf7
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 5ffb364c0d8358a40d692122287efd2a181faa8dc49ab8e784feedd83826f13f

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: list_screen

feature: offlineSync
state: partial_failure
state_visibility: partial_failure

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# offlineSync — partial_failure state

> Auto-generated from screens/offlineSync/ui.yaml @ SHA b0d5c81cece021f7
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> Brand: "Offline sync" — use this EXACT string for any header, app-bar, or splash title; do not invent alternate app names.
> This screen has NO bottom navigation bar, no tabs, no drawer, no FAB. Its ONLY app chrome is the top app bar described in ## Shell. DO NOT invent any other chrome.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: list_screen

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## Composition (top → bottom)
1. **header** (#summary_header) — title: "Offline sync", subtitle: "Last synced 2 h ago · next in ~4 h", right_actions: [Sync now]
2. **card** (#job_result_card) — 3 items: "Loan 000001475 · documents", "FOTest Asha · datatable DATOS_CONTACTO", "Irving Zamora · document “INE frente.jpg”"
3. **card** (#refresh_mode_card) — title: "Refresh", subtitle: "Your records sync only when you tap Sync now — do it before you head out.|refresh_automatic_note"
4. **list** (#offline_records_section) "On this device" — 5 items: "Arin Savings", "Centro Arin", "MARIPOSAS MONARCAS", "Las Margaritas", "Girasoles" —  — on_click: { action: open_record }
5. **fab** (#add_records_fab) — label: "Add records", on_click: { action: add_records }
6. **text** (#first_run_title) — title: "Get ready for offline"
7. **text** (#first_run_body) — value: "Download what you need for today so you can work in villages without signal."
8. **list** (#first_run_contents) — 4 items: "Offline sync", "Refresh", "Downloading 2 records", "Done · 1,037 synced · 3 failed"
9. **text** (#first_run_size) — value: "About %1$s · best on Wi-Fi"
10. **button** (#download_now_button) — label: "Download now", on_click: { action: start_first_run_download, target: first_run_downloading }
11. **text_button** (#later_button) — label: "Later", on_click: { action: skip_first_run, target: applock }
12. **text** (#first_run_progress_line) — value: "%1$d of %2$d clients · %3$s of %4$s"

## State-specific behavior
- Custom state "Partial Failure" — render per the composition below.

## Content source manifest
- demo-data.items.failedItems[0..2]
- ui.yaml#/components[#offline_records_section].properties.items[0..4]
- demo-data.items[0..3]

## Components (vocabulary used in this prompt)
- button
- card
- fab
- header
- list
- text
- text_button

## Shell (app-shell resolved for this state)
- This screen shows NO bottom navigation, NO tabs and NO drawer.
- Top app bar: SHOWN, title "Offline sync", leading back icon button. Render it as the screen's header row above the composition.
- Render NO other app chrome.

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist (MANDATORY)

Before returning the rendered mockup, verify ALL of these are true. If any fails, FIX the output and re-render.

- [ ] **Per-state shape:** the render shows ONLY this state ("partial_failure"). Do not blend multiple states into one mockup.
- [ ] **Realistic content:** every text label and data point is realistic, believable, and consistent with the ILLUSTRATIVE sample content above (this project's own domain). Figures may differ from the samples as long as they are realistic and of the same kind/magnitude — verbatim reproduction is NOT required. NO lorem, NO generic numbered placeholders, NO empty strings.
- [ ] **Token fidelity:** colors come from the uploaded design system (primary/secondary/surface/etc.) by name; spacing comes from declared scale tokens. No invented hex codes, no invented size literals.
- [ ] **Component vocabulary:** every component in the render maps to a named design-system component (Card, FAB, BottomBar, etc.) — no invented or off-system components.
- [ ] **Archetype honored:** the layout follows the "list_screen" archetype skeleton — composition order top → bottom matches the Composition section.
- [ ] **App-shell parity:** if a bottom nav, top app bar, or FAB appears in the render, it matches the resolved shell from the app-shell config. Shell elements are either present-and-consistent OR absent — never partial.
- [ ] **Every affordance leads somewhere:** each button, link, tab and card that LOOKS interactive resolves to a real destination — a route in this project or a section on this page. Nothing is decorative-but-clickable, and nothing points at a page that does not exist.
- [ ] **No em-dashes:** copy you write contains NO em-dash character. Use a colon, a comma, or a full stop instead — including inside <title>, headings, and any separator between a page name and the brand name. Copy quoted in this prompt is reproduced VERBATIM, punctuation included; never reword declared text to satisfy this check.
- [ ] **One shape system:** corner radii come from at most THREE distinct values across the whole render. Do not mix many radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** design the compact phone layout first, then widen it — Tailwind md: (medium) turns it into two columns or list-detail as the screen spec's tablet layout describes, lg: (expanded) caps content width and adds columns. No fixed-width root and no phone-width max-w cap; a single stacked column at every width is a fail.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
