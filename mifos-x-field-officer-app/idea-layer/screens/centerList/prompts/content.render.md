---
ui_yaml_sha: 5271cba32eeb71a92f978c54c1fabd104a7719b1f6ff4471f1005a4ba96ea30b
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 7cbd571dc694d7fbb2277b9c38b3d9c0815f34f4982139c43f5e9d0007d40a74

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: index_list

feature: centerList
state: content
state_visibility: content

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# centerList — content state

> Auto-generated from screens/centerList/ui.yaml @ SHA 6ebba6cbcf520fb6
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
1. **toolbar** (#toolbar) — description: "One row: the outlined search field (leading search icon, clear icon while text is present) filling the width, and the filter toggle icon button beside it. Search matches name, account number and external ID as the officer types; nothing reaches the server.", items: [search_hint, filter (filter_list)] (render EXACTLY these, in this order — do not rename, add, or drop any)
2. **panel** (#filter_panel) — description: "Two labelled chip rows and a text button. "Sort by": Name · Account no. · Activation date (single-select FilterChips; tapping the selected one clears it). "Office": one FilterChip per office present in the loaded rows (multi-select). Then a "Clear filters" text button.", items: [filter_clear] (render EXACTLY these, in this order — do not rename, add, or drop any), visible_when: conditional (filtersVisible) — hide unless this state's demo data shows it
3. **chip_row** (#status_chips) — description: "Always visible under the search row: All (6) · Active (4) · Pending (1) · Closed (1), a horizontally scrolling row of single-select FilterChips. Each non-All chip carries a small dot in its status tone AND its text, so status never rests on colour. Counts are computed from the loaded rows after search and office filters; during loading the chips show without counts.", items: [all, active, pending, closed] (render EXACTLY these, in this order — do not rename, add, or drop any), on_click: { action: filter_status }
4. **text** (#result_count) — description: "Small onSurfaceVariant label above the grid: '6 centers', or '1 of 6 centers' when search, status or office narrows the list (plural-aware).", text: "result_count"
5. **grid** (#center_grid) — 6 items: "Centro Las Flores", "Centro San Miguel", "Centro Guadalupe Victoria", "Centro Santa Rosa de Lima", "Centro El Mirador", "Centro Benito Juárez Norte". Each item: Center cards in a pull-to-refresh grid: one per row on a phone, two on a tablet, three on wide screens, with bottom padding so the Create FAB never covers the last card. Each card is an outlined surface card with the medium corner shape; the whole card is the tap target, no trailing chevron. Card, top to bottom: row 1, a rounded icon tile on primary-container with a location pin icon, the center name in title weight, and at the end a small status pill with an icon and a word: "Active" (green-tinted secondary container, check icon), "Pending" (amber tertiary container, clock icon), "Closed" (neutral grey). Row 2, muted small tabular numerals: "#000000001 · CEN-001" (external ID only when present) with a small synced check at the end when the center is saved for offline. Row 3, a meta row of small icons with labels: person icon "Irving Zepeda", calendar icon "Active since 5 Feb 2024" (or "Submitted 10 Mar 2025" for a pending center). Colour is never the only status signal. — on_click: { action: open_center }
6. **fab** (#create_fab) — description: "Extended floating action button at the bottom end: add icon + 'Create New Center', the same FAB style as the client and group lists.", label: "create", icon: "add", visible_when: conditional (onCreateCenter wired (never a FAB that goes nowhere) and the) — hide unless this state's demo data shows it, on_click: { action: create_center }

## State-specific behavior
- Fully populated with the real demo content listed below.

## Content source manifest
- demo-data.center_grid[0..5]

## Components (vocabulary used in this prompt)
- chip_row
- fab
- grid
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

- [ ] **Per-state shape:** the render shows ONLY this state ("content"). Do not blend multiple states into one mockup.
- [ ] **Realistic content:** every text label and data point is realistic, believable, and consistent with the ILLUSTRATIVE sample content above (this project's own domain). Figures may differ from the samples as long as they are realistic and of the same kind/magnitude — verbatim reproduction is NOT required. NO lorem, NO generic numbered placeholders, NO empty strings.
- [ ] **Token fidelity:** colors come from the uploaded design system (primary/secondary/surface/etc.) by name; spacing comes from declared scale tokens. No invented hex codes, no invented size literals.
- [ ] **Component vocabulary:** every component in the render maps to a named design-system component (Card, FAB, BottomBar, etc.) — no invented or off-system components.
- [ ] **Archetype honored:** the layout follows the "index_list" archetype skeleton — composition order top → bottom matches the Composition section.
- [ ] **App-shell parity:** if a bottom nav, top app bar, or FAB appears in the render, it matches the resolved shell from the app-shell config. Shell elements are either present-and-consistent OR absent — never partial.
- [ ] **Every affordance leads somewhere:** each button, link, tab and card that LOOKS interactive resolves to a real destination — a route in this project or a section on this page. Nothing is decorative-but-clickable, and nothing points at a page that does not exist.
- [ ] **No em-dashes:** copy you write contains NO em-dash character. Use a colon, a comma, or a full stop instead — including inside <title>, headings, and any separator between a page name and the brand name. Copy quoted in this prompt is reproduced VERBATIM, punctuation included; never reword declared text to satisfy this check.
- [ ] **One shape system:** corner radii come from at most THREE distinct values across the whole render. Do not mix many radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** design the compact phone layout first, then widen it — Tailwind md: (medium) turns it into two columns or list-detail as the screen spec's tablet layout describes, lg: (expanded) caps content width and adds columns. No fixed-width root and no phone-width max-w cap; a single stacked column at every width is a fail.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
