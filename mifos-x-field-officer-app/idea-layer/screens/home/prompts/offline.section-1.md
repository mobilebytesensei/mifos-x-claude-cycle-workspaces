# home — offline state — section 1/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **search_bar** (#search_bar) — description: "M3 search bar (56dp pill, surfaceContainerHigh) at the top; trailing a sync icon with a count badge, then the 32dp circular avatar (photo, else initials). No app name or logo.", on_click: { action: open_search, target: search }
2. **header** (#greeting) — title: "Good morning, %1$s"
3. **card** (#next_stop_card) — title: "Next stop", right_actions: [Start collection, Directions]
4. **action_grid** (#your_actions) — title: "Your actions", description: "up to 8 round tonal icon buttons with labels, 4 per row; only permitted actions, in this order", items: [Collect (payments), Repayment (currency_rupee), Deposit (savings), New client (person_add), Loan application (request_quote), Open savings (account_balance_wallet), Add note (edit_note), Upload document (upload_file)] (render EXACTLY these, in this order — do not rename, add, or drop any)
