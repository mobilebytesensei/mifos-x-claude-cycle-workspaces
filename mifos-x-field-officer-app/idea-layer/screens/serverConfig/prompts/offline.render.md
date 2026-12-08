---
ui_yaml_sha: 83e52937fdae8c6ac524f5a6f37c33f7064cfe69a3a8571de060751a0cfeb790
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: daa72d8c6ee4f86eca7efd9031d8d4a79da2dbc09485588dc5d7b5d08d9a631f

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: settings

feature: serverConfig
state: offline
state_visibility: offline

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# serverConfig — offline state

> Auto-generated from screens/serverConfig/ui.yaml @ SHA 4c403e60c467fdb7
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> Brand: "Server" — use this EXACT string for any header, app-bar, or splash title; do not invent alternate app names.
> This screen has NO bottom navigation bar, no tabs, no drawer, no FAB. Its ONLY app chrome is the top app bar described in ## Shell. DO NOT invent any other chrome.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: settings

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## Composition (top → bottom)
1. **top_app_bar** (#top_app_bar) — title: "Server"
2. **banner** (#offline_banner) — text: "You're offline. Testing and switching servers need a connection."
3. **card** (#in_use_card) — content: "server name, host · tenant, an 'In use' chip; when signed in, 'Signed in as '"
4. **section_header** (#demo_section_header) — text: "Try a demo", supporting: "Try the app with sample data. Shared with everyone — never enter real client information.", on_click: { action: toggle_demo_section }
5. **text** (#demo_last_updated) — text: "Updated %1$s"
6. **list_item** (#demo_instance_row) — content: "name, host · tenant, a 'Demo' badge, and the roles you can try as chips"
7. **assist_chip** (#try_as_role_chip) — label: "Try as %1$s", on_click: { action: try_as_role, target: signin }
8. **text_button** (#use_server_button) — label: "Use", visible_when: conditional (row is not the server in use) — hide unless this state's demo data shows it, on_click: { action: use_server, target: switch_confirm }
9. **section_header** (#own_section_header) — text: "Your servers"
10. **list_item** (#own_server_row) — content: "name, host · tenant; Use (when not in use) and an overflow menu", trailing: ["use_server_button", "own_server_menu"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: use_own_server, target: switch_confirm }
11. **overflow_menu** (#own_server_menu) — items: [Edit, Delete, Delete] (render EXACTLY these, in this order — do not rename, add, or drop any)
12. **outlined_button** (#add_server_button) — label: "Add server", icon: "add", on_click: { action: open_add_form, target: add_form }
13. **outlined_text_field** (#name_field) — label: "Name"
14. **outlined_text_field** (#address_field) — label: "Server address", placeholder: "https://fineract.example.org"
15. **outlined_text_field** (#tenant_field) — label: "Tenant ID"
16. **text_button** (#advanced_toggle) — label: "Advanced", on_click: { action: toggle_advanced, target: add_form }
17. **outlined_text_field** (#port_field) — label: "Port", visible_when: conditional (advanced) — hide unless this state's demo data shows it
18. **outlined_text_field** (#api_path_field) — label: "API path", visible_when: conditional (advanced) — hide unless this state's demo data shows it
19. **warning_card** (#http_warning) — text: "This address doesn't use https, so the connection isn't encrypted. Use it only […truncated]", action: "I understand", visible_when: conditional (address starts with http://) — hide unless this state's demo data shows it
20. **outlined_button** (#test_connection_button) — label: "Test connection", on_click: { action: test_connection, target: test_passed }
21. **button** (#save_server_button) — label: "Save", on_click: { action: save_server, target: content }
22. **text_button** (#cancel_button) — label: "Cancel", on_click: { action: dismiss, target: content }
23. **button** (#confirm_switch_button) — label: "Sign out and switch", on_click: { action: confirm_switch, target: signin }
24. **button** (#open_sync_drafts_button) — label: "Open Sync & Drafts", on_click: { action: open_sync_drafts, target: syncanddrafts }
25. **text_button** (#retry_button) — label: "Retry", on_click: { action: retry_list, target: loading }

## State-specific behavior
- Error state: render ONLY the components in the composition below. It declares NO illustration — do not add one. Keep its declared Retry action.

## Content source manifest
- (no demo collections bound for this state)

## Components (vocabulary used in this prompt)
- assist_chip
- banner
- button
- card
- list_item
- outlined_button
- outlined_text_field
- overflow_menu
- section_header
- text
- text_button
- top_app_bar
- warning_card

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

- [ ] **Per-state shape:** the render shows ONLY this state ("offline"). Do not blend multiple states into one mockup.
- [ ] **Realistic content:** every text label and data point is realistic, believable, and consistent with the ILLUSTRATIVE sample content above (this project's own domain). Figures may differ from the samples as long as they are realistic and of the same kind/magnitude — verbatim reproduction is NOT required. NO lorem, NO generic numbered placeholders, NO empty strings.
- [ ] **Token fidelity:** colors come from the uploaded design system (primary/secondary/surface/etc.) by name; spacing comes from declared scale tokens. No invented hex codes, no invented size literals.
- [ ] **Component vocabulary:** every component in the render maps to a named design-system component (Card, FAB, BottomBar, etc.) — no invented or off-system components.
- [ ] **Archetype honored:** the layout follows the "settings" archetype skeleton — composition order top → bottom matches the Composition section.
- [ ] **App-shell parity:** if a bottom nav, top app bar, or FAB appears in the render, it matches the resolved shell from the app-shell config. Shell elements are either present-and-consistent OR absent — never partial.
- [ ] **Every affordance leads somewhere:** each button, link, tab and card that LOOKS interactive resolves to a real destination — a route in this project or a section on this page. Nothing is decorative-but-clickable, and nothing points at a page that does not exist.
- [ ] **No em-dashes:** copy you write contains NO em-dash character. Use a colon, a comma, or a full stop instead — including inside <title>, headings, and any separator between a page name and the brand name. Copy quoted in this prompt is reproduced VERBATIM, punctuation included; never reword declared text to satisfy this check.
- [ ] **One shape system:** corner radii come from at most THREE distinct values across the whole render. Do not mix many radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** design the compact phone layout first, then widen it — Tailwind md: (medium) turns it into two columns or list-detail as the screen spec's tablet layout describes, lg: (expanded) caps content width and adds columns. No fixed-width root and no phone-width max-w cap; a single stacked column at every width is a fail.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
