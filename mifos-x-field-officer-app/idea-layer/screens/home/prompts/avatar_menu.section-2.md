# home — avatar_menu state — section 2/3

> Composition fragment. Compose into the parent (avatar_menu.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
3. **bottom_sheet** (#all_actions_sheet) — title: "All actions", description: "full-height sheet (the approved 'All actions' frame): sections Collect money · Clients · Loans · Savings · Records, each a list row with a round icon, title and one-line purpose; only permitted actions; a closing note names the actions done by the supervisor"
4. **menu** (#avatar_menu) — items: [Profile, Settings, Offline & sync, Path tracking, Help, Sign out] (render EXACTLY these, in this order — do not rename, add, or drop any)
