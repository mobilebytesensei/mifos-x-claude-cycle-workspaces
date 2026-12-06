---
ui_yaml_sha: 27b57ad4a5710b73341f1992e4e5ea57cae7602e163efb6dc56409112c23b481
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 514a0fca8aad890c009da9ff517cbe9b90a1ab4ca45399a197d64824970e7378

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: index_list

feature: clientList
state: filtered_empty
state_visibility: filtered_empty

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# clientList — filtered_empty state

> Auto-generated from screens/clientList/ui.yaml @ SHA 626d0807020db3e1
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> DO NOT invent navigation, tabs, or screens beyond the declared app-shell (Home, Clients, Centers, Groups) plus the composition below. Every nav item you render MUST come from that list.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: index_list

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## Composition (top → bottom)
1. **toolbar** (#toolbar) — description: "One row under the shell bar: the search field fills the width (search icon leading, clear icon trailing once text is typed) and the filter toggle icon button sits after it. Hidden in the empty state (there is nothing to search).", items: [search_hint, filters (filter_list)] (render EXACTLY these, in this order — do not rename, add, or drop any)
2. **empty_state** (#filtered_empty_state) — title: "filtered_empty_title", subtitle: "filtered_empty_body", icon: "search_off", action: "clear_filters"
3. **chip_row** (#status_chips) — description: "ALWAYS visible under the toolbar (not inside the filter panel): a horizontally scrolling row of single-select filter chips "All (8) · Active (7) · Pending (1) · Closed (0)", plus Rejected and Withdrawn only when a loaded row has that status. Each count is the loaded rows that pass the current search and office filter with that status, so a chip predicts what tapping it shows. The selected chip is filled primary-container with a check; All is selected by default. Counts render as plain text "(n)" after the label — never a colour-only badge.", items: [status_all, status_active, status_pending, status_closed, status_rejected, status_withdrawn] (render EXACTLY these, in this order — do not rename, add, or drop any), on_click: { action: status_selected }
4. **panel** (#filter_panel) — description: "Expands under the status chips. Label "Sort by" then a row of single-select chips Name · Account no. · Activation date · External ID; label "Office" then one chip per office present in the loaded rows (multi-select); a Clear filters text button at the end. Tapping the selected sort chip clears the sort (back to server order).", items: [clear_filters] (render EXACTLY these, in this order — do not rename, add, or drop any), visible_when: conditional (filter toggle open) — hide unless this state's demo data shows it
5. **text** (#result_count) — description: "One label-medium line in onSurfaceVariant above the grid: the total when nothing filters, "n of total" while any search, status or office filter is on. Announced politely when it changes."
6. **fab** (#create_fab) — description: "Primary floating action button at the bottom end with an add icon; collapses to icon-only while the grid scrolls down and extends to "Create client" at the top.", label: "create", icon: "add", on_click: { action: create_client }

## State-specific behavior
- Custom state "Filtered Empty" — render per the composition below.

## Content source manifest
- (no demo collections bound for this state)

## Components (vocabulary used in this prompt)
- chip_row
- empty_state
- fab
- panel
- text
- toolbar

## Shell (app-shell resolved for this state)
- Home: navigates to home
- Clients: navigates to clients
- Centers: navigates to centers
- Groups: navigates to groups
- Render MUST keep nav/bar elements consistent with the list above — present or absent, never partial.

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist (MANDATORY)

Before returning the rendered mockup, verify ALL of these are true. If any fails, FIX the output and re-render.

- [ ] **Per-state shape:** render ONLY the "filtered_empty" state. Do not blend states.
- [ ] **Realistic content:** every label and figure realistic and of the same kind and magnitude as the samples; exact values may differ. No lorem, no numbered placeholders, no empty strings.
- [ ] **Token fidelity:** colors and spacing by design-system name. No invented hex, no invented size literals.
- [ ] **Component vocabulary:** every component maps to a named design-system component. Nothing off-system.
- [ ] **Archetype honored:** layout follows the "index_list" skeleton; composition order top to bottom.
- [ ] **App-shell parity:** nav / app bar / FAB match the resolved shell exactly, or are absent. Never partial.
- [ ] **Every affordance leads somewhere:** anything that looks interactive resolves to a real destination. Nothing decorative-but-clickable.
- [ ] **No em-dashes:** zero em-dash characters in copy you write, <title> included. Use a colon, comma or full stop. Quoted copy from this prompt is reproduced verbatim, punctuation included.
- [ ] **One shape system:** at most THREE distinct corner radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** compact is single-column; Tailwind md: gives a two-column / list-detail medium layout and lg: a capped multi-column expanded layout. No fixed-width root, no phone-width max-w cap.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
