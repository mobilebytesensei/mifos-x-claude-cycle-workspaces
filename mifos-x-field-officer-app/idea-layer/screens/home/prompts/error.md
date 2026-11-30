---
ui_yaml_sha: 73d62721f6c92cb496b0f706e89ba3457e601bc86be373a4fa13660e7478cc77
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 68856423371d84042800f027946544decb79bbaa6032d53441c120319b8515fc

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: error_state

feature: home
state: error
state_visibility: error

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# home — error state

> Auto-generated from screens/home/ui.yaml @ SHA 7021c72570aae9a6
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

Design the **error** state of the Home dashboard screen for **MifosXDroid**, a trust-first field tool for microfinance loan officers managing clients, collections, and portfolios on Android.

Palette: background #FAFAFB, onSurface #0F172A, onSurfaceVariant #475569, outline #94A3B8, outlineVariant #CBD5E1, primary #4338CA, onPrimary #FFFFFF, primaryContainer #E0E7FF, surfaceVariant #E2E8F0, moneyPositive #0E7A3B, error #B3261E, errorContainer #FFE4E1, onErrorContainer #9F1239.

Shell: Bottom navigation bar in compact (< 600dp) with four destinations: Home (active, filled #4338CA), Clients, Centers, Groups. At md: (600dp) navigation rail replaces the bottom bar, error block spans full content width above side-by-side Quick Actions and Recent list. At lg: (840dp) the rail shows labels and content is centered in a container capped near 1200dp.

**Component 1 - Top App Bar** (64dp tall, full width): Flat white #FFFFFF surface, 1dp #CBD5E1 hairline bottom divider, zero elevation. Start: Mifos X indigo logo mark 24dp, wordmark "MifosXDroid" Outfit SemiBold 18sp #0F172A. Connection pill directly after: 8dp filled circle #0E7A3B + "Online" Outfit Regular 12sp #475569, #E2E8F0 tonal chip, 4dp radius. End, right-aligned, 48dp touch targets: Search icon 24dp #475569, Notifications bell 24dp #475569 with 16dp #B3261E unread badge, 36dp circular avatar "IZ" Outfit Medium 14sp #FFFFFF on #4338CA background. No settings gear.

**Component 2 - Greeting Block** (auto height, 16dp horizontal padding, 12dp vertical padding): Text-only block beneath the top bar, no avatar and no icons. Greeting headline "Good morning, Irving" Outfit SemiBold 22sp #0F172A. Meta line "CENTRAL · Mon 26 Oct 2026 · Mifos field officer gateway" Outfit Regular 13sp #475569, 4dp top margin. Scope chip "My portfolio" Outfit Medium 12sp #4338CA on #E0E7FF, 32dp tall, 16dp horizontal padding, 16dp corner radius, 8dp top margin.

**Component 3 - Error State** (centered, 48dp top margin, 48dp bottom margin, 32dp horizontal padding): dashboard error_state layout: every remote card failed with nothing cached. Centered alert-outline icon 48dp #9F1239 inside a 72dp #FFE4E1 circle. Title "Couldn't load your dashboard" Outfit SemiBold 22sp #0F172A, centered, max 2 lines, 24dp top margin. Body "Check your connection and try again. Quick actions still work." Outfit Regular 14sp #475569, centered, 20sp line height, 48dp horizontal padding, 8dp top margin. Filled "Retry" button: full width minus 64dp insets, 48dp tall, #4338CA background, 12dp corner radius, leading refresh icon 20dp #FFFFFF, label "Retry" Outfit SemiBold 16sp #FFFFFF, 24dp top margin. No illustration, no secondary action link, no stacked card errors. At md: this error block spans the full content width above the Quick Actions and Recent columns.

**Component 4 - Quick Actions Grid** (full width, 16dp horizontal padding, 24dp top margin): Section header "Quick actions" Outfit SemiBold 16sp #0F172A start-aligned. 4-column icon-label tile grid: each tile 48dp minimum touch target, 40dp #E0E7FF tonal square 8dp radius, 24dp icon #4338CA centered, Outfit Medium 12sp #475569 label below. Render EXACTLY these seven tiles in order: New client (person_add), New group (groups), New centre (domain), Collection sheet (fact_check), Run reports (bar_chart), Search (search), Path Tracker (person_pin_circle). No other tiles. At md: Quick Actions and Recently Opened share a two-column layout row.

**Component 5 - Recently Opened List** (full width, 16dp horizontal padding, 16dp top margin, 24dp bottom padding): Section header "Recently opened" Outfit SemiBold 16sp #0F172A. Card wrapper: flat #FFFFFF surface, 1dp #CBD5E1 outline, 12dp corner radius, 16dp inner padding. List rows 56dp tall: 24dp entity-type icon #4338CA flush left, record name Outfit Medium 14sp #0F172A, account number Outfit Regular 12sp #475569 trailing, type chip Outfit Regular 11sp #475569 on #E2E8F0. 1dp #CBD5E1 row divider between items, last row no divider. At md: this card sits beside the Quick Actions grid in the two-column row.

DO NOT use em-dash anywhere in text. DO NOT make any headline >3 lines or any subtitle >25 words. DO NOT break the page theme between sections. DO NOT place light text on light buttons or dark text on dark buttons.

The calm indigo #4338CA on a clean white surface keeps MifosXDroid composed and legible even when every remote card fails. The single Retry action and the still-available Quick actions give a field officer a clear, non-alarming path forward without breaking the professional minimalist tone.

↑↑↑ MOCKUP PROMPT
