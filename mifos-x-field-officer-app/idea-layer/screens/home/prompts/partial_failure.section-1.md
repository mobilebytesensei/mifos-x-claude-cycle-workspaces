# home — partial_failure state — section 1/3

> Composition fragment. Compose into the parent (partial_failure.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **top_app_bar** (#top_bar) — title: "MifosXDroid", description: "ONE flat 64dp row, every item vertically centred on the same line, white surface with a […truncated]", right_actions: [search, notifications, Profile]
2. **header** (#header) — title: "Good morning, Irving", subtitle: "CENTRAL · Mon 26 Oct 2026 · Mifos field officer gateway", description: "Greeting block BELOW the top bar, TEXT ONLY: the greeting headline, one muted meta line […truncated]"
3. **card** (#collections_card) — title: "Today's collections", subtitle: "14 clients due · MX$18,450 due · MX$6,200 collected · 3 overdue", description: "Card header is ONE row: "Today's collections" at the start and the "Open collection sheet […truncated]", items: [Clients due today, Due today, Collected, Overdue clients] (render EXACTLY these, in this order — do not rename, add, or drop any), right_actions: [Open collection sheet]
