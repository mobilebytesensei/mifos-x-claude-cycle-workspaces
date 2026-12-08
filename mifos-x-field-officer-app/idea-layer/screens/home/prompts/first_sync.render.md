---
ui_yaml_sha: 7793cfe208c1823ab8e7c4bf3fc89f146b7d68ebfb6dc433304a8c4519e066c6
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: d7aa02491353866cac5a02581ee9021c6ffc7e162a394432d1ec177e115d660f

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: dashboard

feature: home
state: first_sync
state_visibility: first_sync

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# home — first_sync state

> Auto-generated from screens/home/ui.yaml @ SHA 202b9c2eea6db094
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> Brand: "Good morning, %1$s" — use this EXACT string for any header, app-bar, or splash title; do not invent alternate app names.
> DO NOT invent navigation, tabs, or screens beyond the declared app-shell (Home, Clients, Centers, Groups) plus the composition below. Every nav item you render MUST come from that list.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: dashboard

## Visual treatment (professional design brief — honor this hierarchy)
- Lead with ONE bold summary HERO for the primary KPI — a full-width brand-gradient card (`gradient-hero-from`→`gradient-hero-to`, `on-hero` text) with the value in the display scale and a subtle sparkline; it must visually dominate.
- Below the hero, a responsive GRID of secondary stat cards — each a `surface` tile LIFTED BY A SOFT DROP SHADOW (raised, NOT flat outline-bordered boxes), generously rounded, with a colored icon chip (`chart-1`..`chart-5`), the value large in tabular-mono, a muted caption.
- ONLY IF the composition declares them: a compact QUICK-ACTIONS row (icon-over-label buttons in `primary-container`) and a clean RECENT-ACTIVITY list (leading status icon, primary text, trailing timestamp) in its own softly-elevated card. Never add either when the composition does not list it.
- Hierarchy is everything: hero dominates, stat cards equal and softly elevated, generous spacing and rounding, numerics tabular-mono. App-Store fidelity — premium and polished; one focal gradient, the rest clean surfaces lifted by soft shadow.

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: the primary HERO card spans FULL WIDTH; the secondary KPI/stat cards form a COMPACT 2-COLUMN GRID (2×2 for four cards) that is INTENDED and RETAINED at phone width — this dense KPI grid IS the professional dashboard layout, so do NOT collapse the stat cards to a single column. Only genuine list/activity regions remain single-column.
- grid-fit: a stat card whose value is a LONG amount (large currency figure like a full monetary total) MUST span the FULL grid width (both columns) so the figure never truncates, wraps awkwardly, or overflows its cell; compact KPIs (counts, short percentages, small integers) sit two-per-row. Keep every numeric value and its trailing badge fully inside its card — nothing may spill past the card edge.

## Composition (top → bottom)
1. **search_bar** (#search_bar) — description: "M3 search bar (56dp pill, surfaceContainerHigh) at the top; trailing a sync icon with a count badge, then the 32dp circular avatar (photo, else initials). No app name or logo.", on_click: { action: open_search, target: search }
2. **header** (#greeting) — title: "Good morning, %1$s"
3. **progress_row** (#first_sync_row) — description: "one slim surfaceContainerHigh row under the search bar: text + chevron, a thin determinate LinearProgress line at its foot (52/124) — the only progress on Home", text: "Getting your data ready · %1$d of %2$d clients", on_click: { action: open_first_sync, target: offlinesync }
4. **card** (#next_stop_card) — title: "Next stop", right_actions: [Start collection, Directions]
5. **action_grid** (#your_actions) "Your actions" — 8 items: "Collect", "Repayment", "Deposit", "New client", "Loan application", "Open savings", "Add note", "Upload document". Each item: up to 8 round tonal icon buttons with labels, 4 per row; only permitted actions, in this order
6. **bottom_sheet** (#all_actions_sheet) — title: "All actions", description: "full-height sheet (the approved 'All actions' frame): sections Collect money · Clients · Loans · Savings · Records, each a list row with a round icon, title and one-line purpose; only permitted actions; a closing note names the actions done by the supervisor"
7. **list** (#needs_attention) "Needs attention" — 3 items: "Overdue follow-ups", "Repayments due today", "Documents missing"
8. **list** (#waiting_for_approval) "Waiting for approval" — 2 items: "Business loan ₹30,000 · Lakshmi Devi", "New client · Meena Kumari". Each item: items this user submitted, each with who acts next and how long it has waited; a status chip at the end (Pending amber, Activation neutral)
9. **avatar_row** (#recent_clients) — title: "Recent clients", description: "up to 5 circular client photos (initials fallback) with first names, from the local recently-opened list"
10. **list** (#your_reports) "Your reports" — 3 items: "Collection sheet summary", "Overdue by centre", "Group summary counts". Each item: up to 3 pinned reports; each row says 'Works offline' (green icon) or 'Needs network' (cloud-off icon); 'View all' only when more exist
11. **extended_fab** (#create_fab) — label: "Create", icon: "add", on_click: { action: open_create, target: all_actions_sheet }
12. **navigation** (#nav_bar) — description: "role-derived sections from `navigation` — bar (compact), rail with labels + Create FAB (medium), permanent drawer with app-profile brand header (expanded)"

## State-specific behavior
- Custom state "First Sync" — render per the composition below.

## Content source manifest
- ui.yaml#/components[#your_actions].properties.items[0..7]
- ui.yaml#/components[#needs_attention].properties.items[0..2]
- demo-data.waiting_for_approval[0..1]
- demo-data.your_reports[0..2]

## Components (vocabulary used in this prompt)
- action_grid
- avatar_row
- bottom_sheet
- card
- extended_fab
- header
- list
- navigation
- progress_row
- search_bar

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

- [ ] **Per-state shape:** the render shows ONLY this state ("first_sync"). Do not blend multiple states into one mockup.
- [ ] **Realistic content:** every text label and data point is realistic, believable, and consistent with the ILLUSTRATIVE sample content above (this project's own domain). Figures may differ from the samples as long as they are realistic and of the same kind/magnitude — verbatim reproduction is NOT required. NO lorem, NO generic numbered placeholders, NO empty strings.
- [ ] **Token fidelity:** colors come from the uploaded design system (primary/secondary/surface/etc.) by name; spacing comes from declared scale tokens. No invented hex codes, no invented size literals.
- [ ] **Component vocabulary:** every component in the render maps to a named design-system component (Card, FAB, BottomBar, etc.) — no invented or off-system components.
- [ ] **Archetype honored:** the layout follows the "dashboard" archetype skeleton — composition order top → bottom matches the Composition section.
- [ ] **App-shell parity:** if a bottom nav, top app bar, or FAB appears in the render, it matches the resolved shell from the app-shell config. Shell elements are either present-and-consistent OR absent — never partial.
- [ ] **Every affordance leads somewhere:** each button, link, tab and card that LOOKS interactive resolves to a real destination — a route in this project or a section on this page. Nothing is decorative-but-clickable, and nothing points at a page that does not exist.
- [ ] **No em-dashes:** copy you write contains NO em-dash character. Use a colon, a comma, or a full stop instead — including inside <title>, headings, and any separator between a page name and the brand name. Copy quoted in this prompt is reproduced VERBATIM, punctuation included; never reword declared text to satisfy this check.
- [ ] **One shape system:** corner radii come from at most THREE distinct values across the whole render. Do not mix many radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** design the compact phone layout first, then widen it — Tailwind md: (medium) turns it into two columns or list-detail as the screen spec's tablet layout describes, lg: (expanded) caps content width and adds columns. No fixed-width root and no phone-width max-w cap; a single stacked column at every width is a fail.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
