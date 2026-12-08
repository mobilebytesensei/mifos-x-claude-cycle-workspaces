---
ui_yaml_sha: 83e52937fdae8c6ac524f5a6f37c33f7064cfe69a3a8571de060751a0cfeb790
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 82c064c1fc6392ee40019ee8ba6269a4a659f9ccb84a3923bb8e65c8c9e6efeb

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
> Composition split across section files (Stitch composes them by name).
> This screen has NO bottom navigation bar, no tabs, no drawer, no FAB. Its ONLY app chrome is the top app bar described in ## Shell. DO NOT invent any other chrome.

## Archetype: settings

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## State-specific behavior
- Error state: render ONLY the components in the composition below. It declares NO illustration — do not add one. Keep its declared Retry action.

## Shell (app-shell resolved for this state)
- This screen shows NO bottom navigation, NO tabs and NO drawer.
- Top app bar: SHOWN. Render it as the screen's header row above the composition.
- Render NO other app chrome.

## Composition (top → bottom) — split into 3 sections
1. **section-1** — see screens/serverConfig/prompts/offline.section-1.md
2. **section-2** — see screens/serverConfig/prompts/offline.section-2.md
3. **section-3** — see screens/serverConfig/prompts/offline.section-3.md

## Content source manifest
- (none)

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** compact is single-column; Tailwind md: gives a two-column / list-detail medium layout and lg: a capped multi-column expanded layout. No fixed-width root, no phone-width max-w cap.
