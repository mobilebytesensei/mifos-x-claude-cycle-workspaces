---
ui_yaml_sha: 73d62721f6c92cb496b0f706e89ba3457e601bc86be373a4fa13660e7478cc77
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: bc931cfa39b269b76ceeaf576cc22b15be2c35316d756529a5c9762898021cad

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: dashboard

feature: home
state: offline
state_visibility: offline

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# home — offline state

> Auto-generated from screens/home/ui.yaml @ SHA f20213644e6249e4
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

Design the **offline** state of the **home** screen for **MifosXDroid**, a trust-first field tool for microfinance loan officers, rendering cached daily figures with amber staleness signals on a calm professional dashboard.

Palette: background #FAFAFB, on-surface #0F172A, on-surface-variant #475569, outline-variant #CBD5E1, surface-variant #E2E8F0, primary #4338CA, on-primary #FFFFFF, primary-container #E0E7FF, on-primary-container #1F1D75, tertiary #D97706, tertiary-container #FEF3C7, on-tertiary-container #78350F, money-positive #0E7A3B, money-negative #B3261E.

Shell: Bottom navigation bar (compact phone) with four destinations: Home (active, indigo #4338CA indicator), Clients, Centers, Groups; at md breakpoint the bottom bar becomes a navigation rail at the left edge and the content area widens to two cards per row; top app bar visible at all breakpoints.

**Component 1 - Top App Bar** (64dp tall, full width): One flat row, background #FAFAFB, 1dp hairline bottom divider #CBD5E1, all items vertically centred. Start: 24dp Mifos X logo mark #4338CA, then "MifosXDroid" Outfit SemiBold 18sp #0F172A, then inline amber offline pill (8dp amber dot #D97706, label "Offline" Outfit Medium 12sp #78350F, background #FEF3C7, 6dp radius). End, evenly spaced 48dp touch targets: Search icon 24dp #475569; Notifications bell 24dp #475569 with 6dp red unread badge #B3261E; 36dp circular avatar background #E0E7FF, initials "IZ" Outfit Medium 14sp #4338CA. No settings gear in the bar.

**Component 2 - Header** (auto height, full width, 16dp horizontal padding, 16dp top gap): Text-only greeting block on #FAFAFB. Title "Good morning, Irving" Outfit SemiBold 22sp #0F172A. Meta line Outfit Regular 13sp #475569 immediately below: "CENTRAL · Mon 26 Oct 2026 · Offline · Updated 2 h ago". Below the meta line a small tonal chip "My portfolio" Outfit Medium 12sp #4338CA on background #E0E7FF, 16dp radius. No avatar and no icons in this block.

**Component 3 - Card** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1): Today's collections card, flat surface #FAFAFB. Header ONE row, same baseline: "Today's collections" Outfit SemiBold 15sp #0F172A at start, "Cached" Outfit Regular 11sp #475569 muted label at center, "Open collection sheet" Outfit Medium 13sp #4338CA text action at end. Body: 2-column Grid (2 rows x 2 columns), each cell 72dp tall, hairline cell dividers #CBD5E1. (1) caption "Clients due today" Outfit Regular 12sp #475569, value "14" Outfit Bold 24sp #0F172A. (2) caption "Due today", value "MX$18,450" Outfit Bold 24sp #0F172A emphasised. (3) caption "Collected", value "MX$6,200" Outfit Bold 20sp #0E7A3B. (4) caption "Overdue clients", value "3" Outfit Bold 20sp #B3261E.

**Component 4 - Card** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1): Work queue dashboard card, flat surface #FAFAFB. Header ONE row, same baseline: "Work queue" Outfit SemiBold 15sp #0F172A at start, amber Chip Row "25 pending" Outfit Medium 11sp #78350F background #FEF3C7 adjacent to the title, "Cached" Outfit Regular 11sp #475569 at end. Body: seven compact 56dp rows, no row dividers. Each row: 36dp tinted rounded icon square (6dp radius), label Outfit Regular 14sp #0F172A, count chip at end, chevron 16dp #475569. Row 1: amber-tinted square, "Checker inbox tasks", amber chip "7". Row 2: amber-tinted, "Loans awaiting approval", amber chip "12". Row 3: indigo-tinted square, "Approved, awaiting disbursal", indigo chip "6". Row 4: emerald-tinted, "Clients pending activation", emerald chip "4". Row 5: neutral #E2E8F0 square, "Pending reschedule requests", muted chip "0" dimmed but still tappable. Row 6: neutral, "My unsynced drafts", neutral chip "3" live and tappable offline.

**Component 5 - List** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1): Meetings today card, flat surface #FAFAFB. Header ONE row, same baseline: "Meetings today" Outfit SemiBold 15sp #0F172A at start, "Cached" Outfit Regular 11sp #475569 at end. Body: three 56dp rows, 1dp dividers #CBD5E1. Each row: leading 36dp calendar icon square on #E0E7FF, primary text Outfit Regular 14sp #0F172A, sub-text Outfit Regular 12sp #475569, trailing chevron 16dp #475569. Row 1: "Village Bank - Tlalpan", "9:00 AM · 8 members". Row 2: "COACREDIT - Iztapalapa", "10:30 AM · 5 members". Row 3: "Individual meeting - Rosa M.", "11:45 AM · 1 member".

**Component 6 - Card** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1): Portfolio at a glance dashboard card, flat surface #FAFAFB. Header ONE row, same baseline: "Portfolio at a glance" Outfit SemiBold 15sp #0F172A at start, "Cached" Outfit Regular 11sp #475569 at end. Body: 2-column Grid, 9 cells; full-width cells for long currency amounts. "Active clients" "1,098" Outfit Bold 20sp #0F172A. "Active loans" "60". "Outstanding" full-width cell "MX$1,284,500" Outfit Bold 22sp #0F172A. "Overdue" "MX$42,100" Outfit Bold 18sp #B3261E. "Loans in arrears" "8". "PAR" "7.5%" Outfit Bold 18sp #B3261E. "Savings balance" full-width "MX$215,200" Outfit Bold 20sp #0E7A3B. "Groups" "23". "Centres" "4". All captions Outfit Regular 12sp #475569.

**Component 7 - Action Grid** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1): Quick actions dashboard card, flat surface #FAFAFB. Header: "Quick actions" Outfit SemiBold 15sp #0F172A. Body: 4-column icon-over-label grid; each 72dp cell on #E0E7FF background, 12dp radius, icon 24dp #4338CA above label Outfit Regular 12sp #0F172A. Seven cells: "New client" (person_add), "New group" (groups), "New centre" (domain), "Collection sheet" (fact_check), "Run reports" (bar_chart), "Search" (search), "Path Tracker" (person_pin_circle). All 7 cells tappable while offline.

**Component 8 - List** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1): Recently opened card, flat surface #FAFAFB. Header ONE row, same baseline: "Recently opened" Outfit SemiBold 15sp #0F172A at start, "View all" Outfit Medium 13sp #4338CA text action at end. Body: three 56dp rows, 1dp dividers #CBD5E1. Each row: leading 36dp type icon square on #E2E8F0, primary text Outfit Regular 14sp #0F172A, sub-text Outfit Regular 12sp #475569, trailing chevron. Row 1: "Rosa Martinez", "Client · opened 1 h ago". Row 2: "Loan #00123456", "Loan account · 3 h ago". Row 3: "Village Bank - Tlalpan", "Group · 5 h ago".

DO NOT use em-dash anywhere in text. DO NOT make any headline >3 lines or any subtitle >25 words. DO NOT break the page theme between sections. DO NOT place light text on light buttons or dark text on dark buttons.

Scrollable vertical layout on #FAFAFB, 32dp horizontal insets, 16dp vertical gap between all cards. The amber #D97706 offline pill and the "Cached" label woven into each data card header give the loan officer an immediate read of data freshness; the flat hairline-outlined cards on white keep the professional calm a data-dense field dashboard demands, while indigo #4338CA on action chips and avatar anchors every interaction in trust.

↑↑↑ MOCKUP PROMPT
