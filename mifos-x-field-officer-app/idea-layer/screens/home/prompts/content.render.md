---
ui_yaml_sha: 73d62721f6c92cb496b0f706e89ba3457e601bc86be373a4fa13660e7478cc77
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 3534c33981f4665ea7a9cabe7f455fcddc20fbeb13936512834ab0182410e5a2

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: dashboard

feature: home
state: content
state_visibility: content

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# home — content state

> Auto-generated from screens/home/ui.yaml @ SHA 48befc6a91db3ad1
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

Design the content state of the Home screen for **MifosXDroid**, a trust-first field officer dashboard for microfinance loan officers at Mifos X / Fineract institutions, Outfit font on light theme, 393x852dp (Pixel 5) compact reference expanding responsively at md (600dp) into a two-column split with navigation rail, and at lg (840dp) into a capped-width expanded layout; bottom nav on compact.

Palette: background #FAFAFB, surface #FAFAFB, onSurface #0F172A, onSurfaceVariant #475569, outline #94A3B8, outlineVariant #CBD5E1, primary #4338CA, onPrimary #FFFFFF, primaryContainer #E0E7FF, secondary #059669, tertiary #D97706, tertiaryContainer #FEF3C7, moneyPositive #0E7A3B, moneyNegative #B3261E.

Shell: Bottom navigation on compact (less than 600dp) with four destinations: Home, Clients, Centers, Groups; navigation rail replaces the bottom bar at md (600dp) and wider; top app bar present in all size classes.

**Component 1 - Top App Bar** (64dp tall, full width): Flat white #FFFFFF surface with a 1dp bottom divider #CBD5E1, zero elevation, zero corner radius. Left cluster left-aligned: 28dp Mifos X square logo mark, wordmark "MifosXDroid" Outfit Medium 16sp #0F172A, then a small connection pill (4dp filled circle #059669 with "Online" Outfit Regular 12sp #0E7A3B, fill #D7F5E3, 12dp radius), all items vertically centred on one baseline. Right cluster right-aligned with even spacing: 48dp Search icon button #475569, 48dp Notifications bell icon button with a 16dp red filled badge #B3261E showing unread count Outfit Bold 10sp #FFFFFF, 36dp circular avatar fill #E0E7FF initials "IZ" Outfit Medium 13sp #4338CA. No settings gear anywhere in this dashboard top bar.

**Component 2 - Greeting Header** (auto height, 16dp horizontal padding, 12dp top 8dp bottom): Text-only greeting block directly below the top bar. Headline "Good morning, Irving" Outfit SemiBold 22sp #0F172A full-width single line. Meta line "CENTRAL · Mon 26 Oct 2026 · Mifos field officer gateway" Outfit Regular 13sp #475569 single line ellipsis-end. Scope chip "My portfolio" Outfit Regular 12sp #4338CA fill #E0E7FF 16dp radius 24dp tall, placed 6dp below the meta line. No avatar, settings icon, or action buttons in this block; those live in the top bar.

**Component 3 - Card** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1, fill #FAFAFB, 16dp internal padding): Card header is one row: title "Today's collections" Outfit SemiBold 15sp #0F172A start-aligned, text button "Open collection sheet" Outfit Medium 14sp #4338CA end-aligned, both vertically centred on the same baseline, the action never placed below the title. Body: 2-column KPI grid retained at 2 columns on phone, never collapsed to single column. Four cells in order: "Clients due today" count Outfit SemiBold 20sp #0F172A; "Due today" currency Outfit SemiBold 20sp #0F172A emphasised, spans both columns when the amount is long; "Collected" currency Outfit SemiBold 20sp #0E7A3B money-positive; "Overdue clients" count Outfit SemiBold 20sp #B3261E money-negative. Each cell: label Outfit Regular 12sp #475569 sits above the figure. Flat card, no shadow.

**Component 4 - Card** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1, fill #FAFAFB, 16dp padding): Card header one row: title "Work queue" Outfit SemiBold 15sp #0F172A start-aligned, an amber count pill "25 pending" Outfit Medium 11sp #D97706 fill #FEF3C7 10dp radius placed beside the title. Body: six compact list rows each 56dp tall, divided by 1dp #CBD5E1 rules. Each row left to right: 32dp rounded-square icon container (tinted per category, 8dp radius) with 18dp centred icon, row label Outfit Regular 14sp #0F172A, flex spacer, count chip Outfit Medium 12sp (amber fill #FEF3C7 text #D97706 for approvals; indigo fill #E0E7FF text #4338CA for disbursals; emerald fill #D7F5E3 text #0E7A3B for clients; neutral #F1F3F4/#475569 otherwise; muted #F1F3F4/#94A3B8 when count is zero), 16dp chevron-right icon #475569. Rows in exact order: "Checker inbox tasks", "Loans awaiting approval", "Approved, awaiting disbursal", "Clients pending activation", "Pending reschedule requests", "My unsynced drafts". No tall tiles.

**Component 5 - List** (full width minus 32dp insets, inside a card container: 12dp radius, 1dp outline #CBD5E1, fill #FAFAFB, 16dp padding): Header one row: "Meetings today" Outfit SemiBold 15sp #0F172A start, text action "View all" Outfit Medium 14sp #4338CA end, same baseline. Each meeting row 56dp tall: 36dp rounded-square entity icon container fill #E0E7FF with 20dp icon #4338CA, entity name Outfit Regular 14sp #0F172A primary, then time and member count Outfit Regular 13sp #475569 secondary, chevron 16dp #475569. Sample rows: "Centro Arin" (centre, 09:00, 12 members), "Mariposas Monarcas" (group, 10:30, 8 members), "Arin Savings" (group, 14:00, 6 members). 1dp #CBD5E1 dividers between rows.

**Component 6 - Card** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1, fill #FAFAFB, 16dp padding): Header one row: "Portfolio at a glance" Outfit SemiBold 15sp #0F172A start, no trailing action button. Muted subtitle "1,098 active clients · 60 active loans · MX$1,284,500 outstanding · PAR 7.5%" Outfit Regular 13sp #475569 sits below the title. Body: 2-column KPI tile grid, nine non-tappable tiles in order: Active clients, Active loans, Outstanding (currency, full-width cell when amount is long), Overdue (currency #B3261E money-negative), Loans in arrears, PAR (percent), Savings balance (currency), Groups, Centres. Each tile: label Outfit Regular 12sp #475569 above figure Outfit SemiBold 18sp #0F172A. No chevron, no ripple affordance on tiles.

**Component 7 - Action Grid** (full width minus 32dp insets, 12dp radius, 1dp outline #CBD5E1, fill #FAFAFB, 16dp padding): Header one row: "Quick actions" Outfit SemiBold 15sp #0F172A start. Body: 4-column icon grid on compact, seven cells in order: New client (person_add), New group (groups), New centre (domain), Collection sheet (fact_check), Run reports (bar_chart), Search (search), Path Tracker (person_pin_circle). Each cell: 48dp rounded-square container fill #E0E7FF with 24dp centred icon #4338CA, label Outfit Regular 12sp #0F172A below, 8dp gap between icon and label. Grid widens naturally at md within the right column.

**Component 8 - List** (full width minus 32dp insets, inside a card container: 12dp radius, 1dp outline #CBD5E1, fill #FAFAFB, 16dp padding): Header one row: "Recently opened" Outfit SemiBold 15sp #0F172A start, text action "View all" Outfit Medium 14sp #4338CA end, same baseline. Each row 56dp tall: 36dp rounded-square entity type icon container tinted by kind (client fill #E0E7FF icon #4338CA, group fill #D7F5E3 icon #0E7A3B, centre fill #FEF3C7 icon #D97706, loan fill #F1F3F4 icon #475569) with 18dp icon, name Outfit Regular 14sp #0F172A primary, account number Outfit Regular 13sp #475569 secondary, 16dp chevron-right #475569. 1dp #CBD5E1 dividers between rows. Shows last five recently opened records.

DO NOT use em-dash anywhere in text. DO NOT make any headline >3 lines or any subtitle >25 words. DO NOT break the page theme between sections. DO NOT place light text on light buttons or dark text on dark buttons.

Scrollable single column on #FFFFFF at compact with 8dp vertical gaps between flat hairline-outlined cards (1dp #CBD5E1, 12dp radius); at md (600dp) the layout splits into two columns: left column holds the collections card, work queue, and meetings; right column holds portfolio, quick actions, and recently opened; navigation rail replaces the bottom bar at md and wider. The indigo #4338CA on action buttons, avatar, chips, and tappable text creates a calm authoritative field-tool feel calibrated to the minimalist-ui aesthetic; green collected, red overdue, and amber pending semantics give microfinance officers instant data legibility without decorative noise.

↑↑↑ MOCKUP PROMPT
