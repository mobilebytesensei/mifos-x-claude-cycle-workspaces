# home — sync_failed state — section 1/3

> Composition fragment. Compose into the parent (sync_failed.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **search_bar** (#search_bar) — description: "M3 search bar (56dp pill, surfaceContainerHigh) at the top; trailing a sync icon with a count badge, then the 32dp circular avatar (photo, else initials). No app name or logo.", on_click: { action: open_search, target: search }
2. **header** (#greeting) — title: "Good morning, %1$s"
3. **inline_alert** (#sync_failed_alert) — text: "%1$d changes couldn't sync", action: "Retry"
4. **card** (#next_stop_card) — title: "Next stop", right_actions: [Start collection, Directions]
5. **action_grid** (#your_actions) "Your actions" — 2 items: "Collect", "Repayment" …and 6 more similar cards. Each item: up to 8 round tonal icon buttons with labels, 4 per row; only permitted actions, in this order
6. **bottom_sheet** (#all_actions_sheet) — title: "All actions", description: "full-height sheet (the approved 'All actions' frame): sections Collect money · Clients · Loans · Savings · Records, each a list row with a round icon, title and one-line purpose; only permitted actions; a closing note names the actions done by the supervisor"
