# Design system log — 2026-12-11

## /design-system (scoped run, KMPPT-106)

**Why:** the settings preview had to be re-rendered with an App lock row, and `/idea-feature-render`
requires `design-system/DESIGN.md`, which this project never had. The `design-system` capability stays
`not_applicable` (owner decision); this run authored only what the render needed.

**Inputs kept as they were:** `design-system/design-tokens.yaml` v1.0.0 (violet #6C63FF, Plus Jakarta Sans,
JetBrains Mono for numerics). Library picker: skipped (`idea-plan.yaml#design_read.library_seed`).
Aesthetic family: taste-default (dials 8/6/4).

**Written:**
- `design-system/DESIGN.md` — @google/design.md spec from the existing tokens; lint 0 errors, 5 warnings.
- `design-system/COMPONENTS.md` — the components DESIGN.md declares, as this app uses them.
- `design-system/design-tokens.v1.0.0.yaml` — immutable snapshot of the tokens at this version.
- `state/DESIGN_SYSTEM_STATE.yaml` — hashes, lint and WCAG findings.
- `idea-plan.yaml#design_read` — aesthetic family, dials, library skip.

**Corrected during the run:** the first DESIGN.md said cards carry no border and use
`surface-container-low`; every existing render uses `surface` + a hairline `outline-variant` border +
level-1 elevation, so DESIGN.md and COMPONENTS.md were corrected to the established design before rendering.

**Findings (not fixed here — brand tokens unchanged):**
- WCAG AA: white on primary #6C63FF is 4.32:1 (needs 4.5:1) — primary buttons and switches.
- Three tokens no component references: `warning`, `warning-container`, `accent`.

**Not done, by decision or because not applicable:**
- Stitch design-system upload: no Stitch project for this template, and an upload is outward-facing.
- `design-system/components/*.yaml` + `PROMPTS_STITCH.md`: this project's component registry is
  `idea-layer/components.yaml`, and per-screen prompts live in `screens/*/prompts/` (stitch-prompt-build).
