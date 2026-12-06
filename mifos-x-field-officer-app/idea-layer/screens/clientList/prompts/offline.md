---
ui_yaml_sha: 27b57ad4a5710b73341f1992e4e5ea57cae7602e163efb6dc56409112c23b481
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: ad11fa92a49d94dcd813881f737eb47e4d6626d101dda0b0b34c14bd1860af45

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: index_list

feature: clientList
state: offline
state_visibility: offline

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# clientList — offline state

> Auto-generated from screens/clientList/ui.yaml @ SHA f1fd7c24f18e905d
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.
> Composition split across section files (Stitch composes them by name).

## Archetype: index_list

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## State-specific behavior
- Error state: render ONLY the components in the composition below. It declares NO illustration — do not add one. It declares NO Retry action — do not add a Retry button or any action the composition does not list.

## Composition (top → bottom) — split into 3 sections
1. **section-1** — see screens/clientList/prompts/offline.section-1.md
2. **section-2** — see screens/clientList/prompts/offline.section-2.md
3. **section-3** — see screens/clientList/prompts/offline.section-3.md

## Content source manifest
- (none)

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** compact is single-column; Tailwind md: gives a two-column / list-detail medium layout and lg: a capped multi-column expanded layout. No fixed-width root, no phone-width max-w cap.
