---
# ─── DESIGN.md — @google/design.md alpha spec ───────────────────────────────
# App Toolkit (kmp-project-template). Authored by /design-system on 2026-12-11 FROM the existing
# design-system/design-tokens.yaml (library skipped on purpose — idea-plan.yaml#design_read).
# design-tokens.yaml stays the rich internal SoT (29 roles × light/dark); this file is the
# agent-facing canonical subset. When the two disagree, design-tokens.yaml wins.
# Lint: npx @google/design.md lint idea-layer/design-system/DESIGN.md
# ─────────────────────────────────────────────────────────────────────────────

name: "app-toolkit"
version: "alpha"
description: "A calm, confident finance utility: one violet brand colour on warm-white surfaces, green for money in, amber for due-soon, red only for errors, and every number set in a monospace face so columns of amounts line up."

# ─── Colors (light theme — the canonical UX surface; dark lives in design-tokens.yaml) ──
colors:
  primary:                    "#6C63FF"
  on-primary:                 "#FFFFFF"
  primary-container:          "#E4E0FF"
  on-primary-container:       "#1A0F6B"
  secondary:                  "#146C2E"
  on-secondary:               "#FFFFFF"
  secondary-container:        "#C3F2CE"
  on-secondary-container:     "#00210A"
  tertiary:                   "#7D5260"
  on-tertiary:                "#FFFFFF"
  tertiary-container:         "#FFD9E3"
  on-tertiary-container:      "#31101C"
  error:                      "#BA1A1A"
  on-error:                   "#FFFFFF"
  error-container:            "#FFDAD6"
  on-error-container:         "#410002"
  warning:                    "#8A5300"
  warning-container:          "#FFDDB3"
  background:                 "#FFFBFE"
  on-background:              "#1C1B1F"
  surface:                    "#FFFBFE"
  on-surface:                 "#1C1B1F"
  surface-variant:            "#E7E0EC"
  on-surface-variant:         "#49454F"
  surface-container-lowest:   "#FFFFFF"
  surface-container-low:      "#F7F2FA"
  surface-container:          "#F3EDF7"
  surface-container-high:     "#ECE6F0"
  outline:                    "#79747E"
  outline-variant:            "#CAC4D0"
  accent:                     "#00BFA5"

# ─── Typography ──────────────────────────────────────────────────────────────
typography:
  h1:
    fontFamily: Plus Jakarta Sans
    fontSize: 1.625rem
    fontWeight: 700
    lineHeight: 1.31
    letterSpacing: 0px
  h2:
    fontFamily: Plus Jakarta Sans
    fontSize: 1.375rem
    fontWeight: 600
    lineHeight: 1.36
    letterSpacing: 0px
  h3:
    fontFamily: Plus Jakarta Sans
    fontSize: 1.125rem
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: 0px
  body:
    fontFamily: Plus Jakarta Sans
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.1px
  label:
    fontFamily: Plus Jakarta Sans
    fontSize: 0.875rem
    fontWeight: 600
    lineHeight: 1.43
    letterSpacing: 0.1px
  caption:
    fontFamily: Plus Jakarta Sans
    fontSize: 0.75rem
    fontWeight: 400
    lineHeight: 1.42
    letterSpacing: 0.2px
  numeric:
    fontFamily: JetBrains Mono
    fontSize: 1rem
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0px

# ─── Rounded (corner radii) ──────────────────────────────────────────────────
rounded:
  xs: 6px
  sm: 10px
  md: 16px
  lg: 20px
  xl: 28px
  full: 9999px

# ─── Spacing (4dp base unit) ─────────────────────────────────────────────────
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px

# ─── Components (token refs {path.to.token}) ─────────────────────────────────
components:
  app-bar:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
  bottom-navigation:
    backgroundColor: "{colors.surface-container}"
    textColor: "{colors.on-surface-variant}"
  app-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  hero-card:
    backgroundColor: "{colors.primary-container}"
    textColor: "{colors.on-primary-container}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    padding: "{spacing.md}"
  button-primary-disabled:
    backgroundColor: "{colors.surface-variant}"
    textColor: "{colors.on-surface-variant}"
    rounded: "{rounded.full}"
    padding: "{spacing.md}"
  button-text:
    textColor: "{colors.primary}"
    rounded: "{rounded.full}"
  text-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.xs}"
    padding: "{spacing.md}"
  text-field-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    rounded: "{rounded.xs}"
    padding: "{spacing.md}"
  list-item:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    padding: "{spacing.md}"
  switch:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
  switch-disabled:
    backgroundColor: "{colors.surface-variant}"
    textColor: "{colors.on-surface-variant}"
    rounded: "{rounded.full}"
  dialog:
    backgroundColor: "{colors.surface-container-high}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.xl}"
    padding: "{spacing.lg}"
  chip:
    backgroundColor: "{colors.secondary-container}"
    textColor: "{colors.on-secondary-container}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
---

## Overview

App Toolkit is the brand-neutral reference app that ships with the Kotlin Multiplatform template:
loan tracking, bill reminders, rate watching and calculators. Its design language is a calm,
confident finance utility — light by default (a designed dark theme exists in
`design-tokens.yaml`), one violet brand colour used sparingly for the thing to do next, and
warm-white surfaces with tonal containers instead of heavy borders. Density is moderate: cards
breathe, but a dashboard still shows its four sources on one screen. Forks re-brand by replacing
the palette and type; the structure below is what stays.

## Colors

- **Primary (violet #6C63FF)** marks the single main action on a screen, the selected tab, and
  focus. Never decoration, never two primary buttons side by side.
- **Secondary (green #146C2E)** means money in, success and "paid". **Warning (amber #8A5300)**
  means due soon or needs attention. **Error (red #BA1A1A)** is only for failures and destructive
  actions such as "Erase data".
- **Tertiary (#7D5260)** is a quiet accent for preference rows (theme) and secondary charts.
- **Accent (teal #00BFA5)** is reserved for chart highlights and positive deltas; it is not a
  button colour.
- Cards sit on `surface` with a 1px `outline-variant` border and level-1 elevation; containers step
  through `surface-container-low` → `surface-container-high` for wells and icon tiles. Card
  accents (the leading icon tile on an app card) take one role colour each.
- The `colors:` block is a closed set. Do not invent a hue.

## Typography

Plus Jakarta Sans for every text role; JetBrains Mono (`numeric`) for every amount, rate, date,
count and ID, so figures align in lists and never reflow as they change. `h1` is screen titles on
hero surfaces, `h2` section headings and the lock-screen prompt, `h3` card titles and top-bar
titles, `body` running text, `label` buttons and row titles, `caption` helper and error text.
Sentence case everywhere; no all-caps labels.

## Layout

Screens use a 16px (`spacing.md`) side gutter and 12–16px gaps between cards in a single column.
Forms and the lock screen cap their content at 400px and centre it, so tablets and desktop never
stretch a field edge to edge. Every screen sits under a top app bar with a back arrow when it is
not a tab root; the signed-in shell adds bottom navigation on phones and a navigation rail on wide
windows. Safe areas are always respected; the IME pushes forms up rather than covering the
primary button.

## Elevation & Depth

Five levels (`elevation.level1`–`level5` in `design-tokens.yaml`), violet-tinted shadows. Cards use
level 1 together with a hairline `outline-variant` border, raised hero cards level 2, the top bar
and bottom navigation level 2, dialogs and sheets level 4 over a scrim.

## Shapes

Cards `rounded.md` (16px); hero cards `rounded.lg` (20px); dialogs and sheets `rounded.xl` (28px);
text fields `rounded.xs` (6px, M3 outlined); chips `rounded.sm`; buttons, switches and FABs are
pills (`rounded.full`).

## Components

- **app-bar** — the top bar: title plus an optional back arrow and up to two actions.
- **bottom-navigation** — tab bar of the signed-in shell (phones only).
- **app-card** — the settings/list row card: leading role-coloured icon tile, title, trailing
  arrow. Tapping anywhere on it does what the arrow does.
- **hero-card** — the one emphasised summary at the top of a dashboard or empty state.
- **button-primary** — the one main action; full width inside forms. Disabled while input is
  incomplete or a check is running.
- **button-text** — secondary actions: "Use biometrics", "Forgot passcode?", dialog actions.
- **text-field** — outlined field with a floating label; `text-field-error` shows the error line
  under it in `error`.
- **list-item** — a row with headline, supporting text and a trailing control (switch).
- **switch** — on/off for a setting that applies immediately; disabled while applying.
- **dialog** — confirmations. A destructive confirm button uses `error` text.
- **chip** — status and filter chips.

## Do's and Don'ts

- Do put every number in the monospace face.
- Do keep one primary action per screen.
- Do show security outcomes in plain words: how many tries are left, how long to wait.
- Don't colour anything red that is not an error or a destructive action.
- Don't leave a card flat: every raised surface carries its elevation level.
- Don't stretch forms wider than 400px.
- Don't add colours, fonts or radii outside this file and `design-tokens.yaml`.
