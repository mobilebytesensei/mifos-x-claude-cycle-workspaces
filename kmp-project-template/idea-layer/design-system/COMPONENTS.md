# App Toolkit - Component Specifications

> **Category**: finance
> **Pattern**: Composite Dashboard + Utility Calculators
> **Last Updated**: 2026-12-11

---

## Component Library

Material Design 3 components as the App Toolkit template uses them. Every value is a token from
`DESIGN.md` / `design-tokens.yaml`; Compose code reaches them through `MaterialTheme` and
`MaterialTheme.spacing` (core/designsystem). Forks re-brand by changing the tokens, not these specs.

---

## Core Components

### 1. Buttons

#### Primary Button (`button-primary`)
**Purpose**: the one main action on a screen.

**Specifications**:
- Background: `colors.primary` · Text: `colors.on-primary`
- Typography: `label` (14sp, weight 600)
- Touch target: 48dp minimum height
- Corner radius: `rounded.full` (pill)
- Width: full width inside forms, capped with the form at 400dp

**States**:
```
Enabled:   bg=primary,          text=on-primary
Pressed:   bg=primary (pressed tint, design-tokens primary_pressed)
Disabled:  bg=surface-variant,  text=on-surface-variant   (button-primary-disabled)
```
Disabled while input is incomplete or a check is running (e.g. the passcode is being verified).

#### Text Button (`button-text`)
**Purpose**: secondary actions — "Use biometrics", "Forgot passcode?", dialog actions.
- Text: `colors.primary`; destructive confirm in a dialog uses `colors.error`
- Typography: `label` · Touch target 48dp

---

### 2. Cards

#### App Card (`app-card`)
**Purpose**: a tappable settings/list row.

**Specifications**:
- Background: `colors.surface` · Text: `colors.on-surface` · 1dp `colors.outline-variant` border
- Elevation: level 1
- Corner radius: `rounded.md` (16dp) · Padding: 12dp inner row
- Leading icon in a tile tinted with the row's accent role (theme → tertiary,
  language / app lock → primary, privacy / sync → secondary); title `body`; trailing
  `arrow_right` icon button
- The whole card is the tap target; the trailing arrow does the same thing

#### Hero Card (`hero-card`)
**Purpose**: the single emphasised summary on a dashboard or empty state.
- Background: `colors.primary-container` · Text: `colors.on-primary-container`
- Corner radius: `rounded.lg` (20dp) · Padding: `spacing.lg`

---

### 3. Inputs

#### Text Field (`text-field`)
- M3 outlined field with a floating label; corner radius `rounded.xs`
- Error: label and supporting line in `colors.error` (`text-field-error`)
- Secret input (passcode): masked, numeric keyboard, `Done` submits

#### Switch (`switch`)
- On: track `colors.primary`, thumb `colors.on-primary`
- Disabled while the change is being applied (`switch-disabled`)
- Applies immediately — no separate save

---

### 4. Lists

#### List Item (`list-item`)
- Headline `label`, supporting text `caption` in `colors.on-surface-variant`
- Trailing control (switch) aligned to the headline; padding `spacing.md`

---

### 5. Navigation

#### Top App Bar (`app-bar`)
- Background `colors.surface`; title `h3`; leading back arrow when not a tab root

#### Bottom Navigation (`bottom-navigation`)
- Signed-in shell on phones: Home, Profile. Background `colors.surface-container`

---

### 6. Feedback

#### Dialog (`dialog`)
- Background `colors.surface-container-high`; corner radius `rounded.xl`; padding `spacing.lg`
- Title `h3`, body `body`; destructive confirm in `colors.error`

#### Chip (`chip`)
- Status and filter chips: `colors.secondary-container`, `rounded.sm`

---

## Screen patterns

### Lock screen
Centred column capped at 400dp: lock icon (`colors.primary`), prompt (`h2`), masked numeric text
field, outcome line in `colors.error` (tries left, or the remaining lockout seconds), full-width
primary button, then text buttons for biometrics and "Forgot passcode?".

### Settings list
Single column of app cards with `spacing.md` gaps under the top app bar, version label (`caption`,
centred) at the end.
