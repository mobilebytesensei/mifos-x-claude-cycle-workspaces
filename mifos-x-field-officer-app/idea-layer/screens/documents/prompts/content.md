---
ui_yaml_sha: 19f573687d34e9cef1d287179febc810a8f965b1e76a575c7ad85fa4eb53b712
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 39f09a93b76a2f11c24445c569927e47537f5dbf1c0d30b99717e0c350f356e0

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: index_list

feature: documents
state: content
state_visibility: content

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# documents — content state

> Auto-generated from screens/documents/ui.yaml @ SHA f5c6f15fe17a2768
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> Brand: "Documents" — use this EXACT string for any header, app-bar, or splash title; do not invent alternate app names.
> This app has NO navigation chrome: no bottom navigation bar, no top app bar, no tabs, no drawer, no FAB. DO NOT invent any. Render ONLY the composition below on a single full-bleed surface.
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
1. **top_app_bar** (#top_bar) — title: "Documents", subtitle: "Loan 000000412", description: "Leading back arrow at the START, then the title Documents with the parent record (Loan 000000412, Client 3, …) as a one-line subtitle under it, and a small count badge (6) after the title. No trailing actions."
2. **toolbar** (#toolbar) — description: "One row: a search field filtering by title, original file name and description as the user types; a sort menu (Number — default, Name, Uploaded date, Category); a Grid / List toggle. The chosen view and sort are remembered on the device.", items: [Search documents, Sort (sort), Switch grid or list view (grid_view)] (render EXACTLY these, in this order — do not rename, add, or drop any)
3. **chip_row** (#category_chips) — description: "An All chip plus one chip per category present, each with its coloured dot and count. Tapping a chip filters the documents to that category. Category is conveyed by text as well as colour.", on_click: { action: filter_category }
4. **grid** (#document_grid) — 6 items: "Solicitud de crédito", "Consulta buró", "Comprobante domicilio", "Carta autorización", "Contrato de crédito firmado", "Estado de cuenta marzo". Each item: Readable document cards: one per row on a phone, two on a tablet, three or four on wide screens. Each card, top to bottom: a row with a number badge (01, 04, 18…) at the start and a file-type badge (PDF, JPG, PNG) at the end; the title in title weight, up to two lines; a category tag (small pill with a coloured dot and its name, e.g. Contrato, Consulta, Identidad y domicilio); the original file name in small monospace muted text on one line, truncated from the START (…-18-CONTRATO_CREDITO_FIRMADO.pdf) with the size after it; then a bottom action row with two labelled text buttons, View (eye icon) and Download (download icon), and a More icon button (three vertical dots) at the end. No delete icon on the card — Edit details, Replace file and Delete live in the More menu. The grid leaves room at the bottom so the Upload FAB never covers the last card.
5. **fab** (#upload_fab) — description: "Extended floating action button at the bottom end: upload icon + "Upload documents". Shown once the record has documents (the empty state carries its own upload tile).", label: "Upload documents", on_click: { action: open_upload }

## State-specific behavior
- Fully populated with the real demo content listed below.

## Content source manifest
- demo-data.document_grid[0..5]

## Components (vocabulary used in this prompt)
- chip_row
- fab
- grid
- toolbar
- top_app_bar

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

- [ ] **Per-state shape:** render ONLY the "content" state. Do not blend states.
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
