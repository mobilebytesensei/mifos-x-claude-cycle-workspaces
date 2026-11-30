---
ui_yaml_sha: 73d62721f6c92cb496b0f706e89ba3457e601bc86be373a4fa13660e7478cc77
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 176e993a38d962125a335f79d86b8ab88c984430425a49a4faad7cead7daa278

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: skeleton_screen

feature: home
state: loading
state_visibility: loading

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# home — loading state

> Auto-generated from screens/home/ui.yaml @ SHA 7961bfc61dd7cd54
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

Design the loading state of the Home screen for **MifosXDroid**, a trust-first field dashboard for microfinance loan officers managing client portfolios outdoors on Android phones.

Palette: background #FAFAFB, surface #FAFAFB, onSurface #0F172A, onSurfaceVariant #475569, primary #4338CA, primaryContainer #E0E7FF, secondary #059669, secondaryContainer #D1FAE5, tertiary #D97706, shimmerBase #F1F5F9, shimmerHighlight #E2E8F0, outlineVariant #CBD5E1, moneyNegative #B3261E.

Shell: bottom navigation bar (compact, 56dp tall) with four destinations Home, Clients, Centers, Groups; hairline top divider #CBD5E1, fill #FAFAFB; md: navigation rail 72dp wide replaces bottom bar, same four destinations vertically stacked, active indicator pill fill #E0E7FF; top app bar 64dp visible; no FAB; no drawer; avatar suppressed this state.

**Component 1 - Top App Bar** (64dp tall, full width): One flat row on #FAFAFB with hairline bottom divider #CBD5E1. Vertically centred items on the same 64dp baseline: Mifos X logo mark 24dp square, then "MifosXDroid" Outfit Medium 18sp #0F172A, then a 60dp x 20dp connection pill (filled dot 6dp #059669 + "Online" Outfit 11sp #059669, fill #D1FAE5, 10dp radius). Right-aligned 48dp icon buttons: Search icon #0F172A, Notifications bell #0F172A with 8dp badge fill #B3261E. Avatar is HIDDEN in this dashboard skeleton_screen loading state; no settings gear anywhere in the bar.

**Component 2 - Greeting Header** (80dp tall, full width, 16dp horizontal padding, 8dp top margin): Text-only block below the top bar. Title "Good morning, Irving" Outfit SemiBold 22sp #0F172A. One muted meta line Outfit Regular 13sp #475569: "CENTRAL · Mon 26 Oct 2026 · Mifos field officer gateway". Tonal scope chip "My portfolio" Outfit Medium 12sp #4338CA, fill #E0E7FF, 16dp radius, 8dp vertical / 12dp horizontal padding. No avatar, no settings icon, no action buttons here.

**Component 3 - Collections Card Skeleton** (card, full width minus 32dp insets, 12dp radius, hairline outline #CBD5E1, 16dp padding, 16dp top margin): Shimmer placeholder for the Today's Collections card. Card header row: 140dp x 16dp shimmer start, 112dp x 14dp shimmer end. Body: 2 x 2 KPI grid, four cells each 56dp tall; each cell: 48dp x 12dp label shimmer top, 80dp x 20dp value shimmer below, 8dp cell gap. Grid stays 2-column on compact and wider breakpoints. Shimmer base #F1F5F9, highlight pulse #E2E8F0, 1200ms horizontal sweep, 6dp radius per piece.

**Component 4 - Work Queue Card Skeleton** (card, full width minus 32dp insets, 12dp radius, hairline outline #CBD5E1, 16dp padding, 12dp top margin): Six 56dp compact row shimmers for Checker inbox, Awaiting approval, Awaiting disbursal, Pending clients, Reschedules, Drafts. Each row: 36dp x 36dp rounded icon shimmer (8dp radius) start-aligned, 160dp x 14dp label shimmer centre, 48dp x 20dp count chip shimmer end-aligned. Hairline #CBD5E1 divider between rows. Shimmer base #F1F5F9, highlight #E2E8F0, staggered 80ms offset per row.

**Component 5 - Meetings Card Skeleton** (card, full width minus 32dp insets, 12dp radius, hairline outline #CBD5E1, 16dp padding, 12dp top margin): Three 64dp meeting row shimmers. Each row: 40dp x 40dp avatar shimmer (8dp radius) left, then 140dp x 14dp name shimmer and 100dp x 12dp kind shimmer stacked right, 4dp gap between lines. 8dp vertical gap between rows. Shimmer base #F1F5F9, highlight #E2E8F0, 1200ms sweep.

**Component 6 - Portfolio Card Skeleton** (card, full width minus 32dp insets, 12dp radius, hairline outline #CBD5E1, 16dp padding, 12dp top margin): Card header row: 140dp x 16dp shimmer start, 112dp x 14dp shimmer end. 2-column tile grid of nine figure shimmers; md: 3 columns. Each tile 64dp tall: 100dp x 12dp label shimmer top, 80dp x 20dp value shimmer below, 8dp between, 12dp between tiles. Shimmer base #F1F5F9, highlight #E2E8F0, 1200ms sweep.

**Component 7 - Quick Actions Shimmer** (full width minus 32dp insets, 12dp top margin): Four 56dp circle shimmers in a single row on compact, each with a 48dp x 12dp label shimmer centred below; md: 7 circles in one row. 16dp gap between items. Shimmer base #F1F5F9, highlight #E2E8F0, 1200ms sweep.

**Component 8 - Recent Records Shimmer** (card, full width minus 32dp insets, 12dp radius, hairline outline #CBD5E1, 16dp padding, 12dp top margin): Header: 100dp x 16dp shimmer. Four 56dp row shimmers: 32dp x 32dp square avatar shimmer (8dp radius) left, 140dp x 14dp title shimmer and 80dp x 12dp kind shimmer stacked right, 4dp between lines. Hairline #CBD5E1 divider between rows. Shimmer base #F1F5F9, highlight #E2E8F0, staggered 80ms per row.

**Component 9 - Bottom Navigation Bar** (56dp tall, full width, compact only; md: navigation rail): Hairline top divider #CBD5E1, fill #FAFAFB. Home active: icon 24dp + label Outfit 12sp both #4338CA, 48dp x 48dp touch target, fill #E0E7FF active indicator. Clients, Centers, Groups inactive: icon + label both #475569. md: 72dp wide rail fixed left, active destination with #E0E7FF pill indicator behind icon.

DO NOT use em-dash anywhere in text. DO NOT make any headline >3 lines or any subtitle >25 words. DO NOT break the page theme between sections. DO NOT place light text on light buttons or dark text on dark buttons.

Calm and unhurried on a near-white #FAFAFB canvas, every flat card outlined at 1dp #CBD5E1 and 12dp radius, the composed patience of a regulated field tool at first open. The indigo #4338CA appears only in the Online pill tint, the scope chip, and the active Home tab, leaving every other surface to the shimmer: #F1F5F9 breathing to #E2E8F0 at 1200ms, steady and professional, calibrated to the minimalist-ui aesthetic of a data-dense outdoor screen.

↑↑↑ MOCKUP PROMPT
