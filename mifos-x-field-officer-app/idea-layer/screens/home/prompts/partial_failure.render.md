---
ui_yaml_sha: 73d62721f6c92cb496b0f706e89ba3457e601bc86be373a4fa13660e7478cc77
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 323725be922bf05a3364c1c4fd2b69abe5237db3d16330993bae43e92329863e

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: dashboard

feature: home
state: partial_failure
state_visibility: partial_failure

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# home — partial_failure state

> Auto-generated from screens/home/ui.yaml @ SHA f04e91671287fae7
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

Design the **partial_failure** state of the Home screen for **MifosXDroid**, a trust-first microfinance field tool for loan officers working outdoors on mid-range Android phones and tablets.

Palette: background #FAFAFB, surface #FAFAFB, on-surface #0F172A, on-surface-variant #475569, outline #94A3B8, outline-variant #CBD5E1, primary #4338CA, on-primary #FFFFFF, primary-container #E0E7FF, secondary #059669, tertiary #D97706, error-container #FFE4E1, on-error-container #9F1239, money-positive #0E7A3B, money-negative #B3261E.

Shell: Bottom navigation bar (compact phone): Home (active), Clients, Centers, Groups. At md breakpoint the bottom bar is replaced by a left navigation rail with the same four destinations. Top app bar visible at all breakpoints. No FAB on this screen.

**Component 1 - Top App Bar** (64dp tall, full width): One flat 64dp row, every item vertically centred on the same baseline. White #FFFFFF surface with a 1dp hairline bottom divider #CBD5E1. Leading group: square Mifos X logo mark 24dp, then "MifosXDroid" wordmark Outfit Medium 16sp #0F172A, then a compact tonal connection pill with a green dot and "Online" label Outfit Regular 11sp #0E7A3B on a #D7F5E3 surface. Trailing group, right-aligned with 48dp touch targets evenly spaced: search icon button #0F172A, notifications bell icon button #0F172A with a small red circular unread badge #B3261E, then a 36dp circular initials avatar "IZ" on primary-container #E0E7FF. No settings gear in this bar; settings is in the avatar menu only. Flat surface, zero elevation, no raised card shape. md breakpoint: navigation rail replaces bottom bar, top bar remains identical.

**Component 2 - Header** (auto height, 16dp vertical padding, full width): Text-only greeting block directly below the top bar. No avatar, no settings icon, no action buttons here. "Good morning, Irving" Outfit SemiBold 22sp #0F172A as the headline. One muted meta line Outfit Regular 13sp #475569: "CENTRAL · Mon 26 Oct 2026 · Mifos field officer gateway". A small tonal chip "My portfolio" Outfit Medium 11sp #4338CA on primary-container #E0E7FF, 4dp radius, 8dp horizontal padding.

**Component 3 - Card** (full width minus 32dp insets, 12dp radius, hairline 1dp outline #CBD5E1, flat #FFFFFF): dashboard card "Today's collections". Card header is a single row: "Today's collections" Outfit SemiBold 15sp #0F172A flush start; "Open collection sheet >" Outfit Medium 13sp #4338CA text button flush end, both on the same baseline. Body: exactly ONE compact inline error row replacing the KPI grid for this partial_failure state. Left: error alert icon 20dp #9F1239. Centre: "Couldn't load this card" Outfit Regular 14sp #9F1239. Right: "Retry" text button Outfit Medium 13sp #4338CA. The row sits on a soft #FFE4E1 tint with 8dp radius. No KPI grid behind the row, no second banner, no rewritten subtitle beneath the header.

**Component 4 - Card** (full width minus 32dp insets, 12dp radius, hairline 1dp outline #CBD5E1, flat #FFFFFF): "Work queue", fully loaded. Card header single row: "Work queue" Outfit SemiBold 15sp #0F172A at start; amber count pill "25 pending" Outfit Medium 11sp #D97706 on #FEF3C7 beside the title. Body: seven compact 56dp rows. Each row: a 32dp tinted rounded icon square, label Outfit Regular 14sp #0F172A, count chip Outfit Medium 12sp on tinted background, trailing chevron 20dp #94A3B8. Rows in declared order: "Checker inbox tasks" amber square 4; "Loans awaiting approval" amber square 7; "Approved, awaiting disbursal" indigo #E0E7FF square 3; "Clients pending activation" emerald #D7F5E3 square 8; "Pending reschedule requests" neutral square 2; "My unsynced drafts" neutral muted 1. Zero-count rows render muted but remain tappable.

**Component 5 - List** (full width minus 32dp insets, 12dp radius, hairline 1dp outline #CBD5E1, flat #FFFFFF): "Meetings today", partial failure. Card header single row: "Meetings today" Outfit SemiBold 15sp #0F172A. Body: exactly ONE compact inline error row, same shape as Component 3. Left: error alert icon 20dp #B3261E. Centre: "Couldn't load this card" Outfit Regular 14sp #475569. Right: "Retry" text button Outfit Medium 13sp #4338CA. No meeting rows behind it, no banner overlay.

**Component 6 - Card** (full width minus 32dp insets, 12dp radius, hairline 1dp outline #CBD5E1, flat #FFFFFF): "Portfolio at a glance", fully loaded. Card header single row: "Portfolio at a glance" Outfit SemiBold 15sp #0F172A at start; "View all >" Outfit Medium 13sp #4338CA text button at end, same baseline. Body: 2-column KPI grid retained at phone width. Nine tiles in declared order: Active clients 1,098; Active loans 60; Outstanding MX$1,284,500 (full-width tile, value Outfit SemiBold 20sp #4338CA for emphasis); Overdue MX$42,300 value #B3261E; Loans in arrears 14; PAR 7.5% value #D97706; Savings balance MX$386,200; Groups 24; Centres 8. Each tile: label Outfit Regular 11sp #475569 above, value Outfit SemiBold 18sp #0F172A below. Tiles flat on #FFFFFF.

**Component 7 - Action Grid** (full width minus 32dp insets, 8dp radius, flat #FFFFFF): "Quick actions", fully loaded. Section header "Quick actions" Outfit SemiBold 13sp #475569. A 4-column wrap grid of seven 72dp icon-over-label tap targets on primary-container #E0E7FF with 8dp radius. Items in declared order: "New client" person_add icon, "New group" groups icon, "New centre" domain icon, "Collection sheet" fact_check icon, "Run reports" bar_chart icon, "Search" search icon, "Path Tracker" person_pin_circle icon. Icons 24dp #4338CA; labels Outfit Regular 11sp #0F172A below each icon. At md breakpoint the grid widens to show two rows of four.

**Component 8 - List** (full width minus 32dp insets, 12dp radius, hairline 1dp outline #CBD5E1, flat #FFFFFF): "Recently opened", fully loaded. Section header "Recently opened" Outfit SemiBold 15sp #0F172A. Three compact 56dp rows: a 32dp colored entity icon square, primary label Outfit Regular 14sp #0F172A, muted type tag Outfit Regular 11sp #94A3B8, trailing timestamp Outfit Regular 11sp #94A3B8. Sample rows: "Lidia Morales Cruz" client 2 min ago, "Centro Arin" centre 18 min ago, "Lucia Fernandez" loan 1 h ago. "View all" Outfit Medium 13sp #4338CA link row at the bottom.

DO NOT use em-dash anywhere in text. DO NOT make any headline >3 lines or any subtitle >25 words. DO NOT break the page theme between sections. DO NOT place light text on light buttons or dark text on dark buttons.

Scrollable column on #FAFAFB. The indigo #4338CA on quick-action tiles, card text buttons and the avatar chip keeps the dashboard purposeful and professional; each failed card shows exactly one inline error row so the officer can see what loaded and retry what did not, without disrupting the rest of the screen, calibrated to the calm minimalist-ui aesthetic.

↑↑↑ MOCKUP PROMPT
