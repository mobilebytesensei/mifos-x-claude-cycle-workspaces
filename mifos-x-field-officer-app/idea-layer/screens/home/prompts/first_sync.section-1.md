# home — first_sync state — section 1/3

> Composition fragment. Compose into the parent (first_sync.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **search_bar** (#search_bar) — description: "M3 search bar (56dp pill, surfaceContainerHigh) at the top; trailing a sync icon with a count badge, then the 32dp circular avatar (photo, else initials). No app name or logo.", on_click: { action: open_search, target: search }
2. **header** (#greeting) — title: "Good morning, %1$s"
3. **progress_row** (#first_sync_row) — description: "one slim surfaceContainerHigh row under the search bar: text + chevron, a thin determinate LinearProgress line at its foot (52/124) — the only progress on Home", text: "Getting your data ready · %1$d of %2$d clients", on_click: { action: open_first_sync, target: offlinesync }
4. **card** (#next_stop_card) — title: "Next stop", right_actions: [Start collection, Directions]
5. **action_grid** (#your_actions) "Your actions" — 2 items: "Collect", "Repayment" …and 6 more similar cards. Each item: up to 8 round tonal icon buttons with labels, 4 per row; only permitted actions, in this order
