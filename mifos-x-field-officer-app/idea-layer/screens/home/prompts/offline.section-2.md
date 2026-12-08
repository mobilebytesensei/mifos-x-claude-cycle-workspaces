# home — offline state — section 2/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
5. **bottom_sheet** (#all_actions_sheet) — title: "All actions", description: "full-height sheet (the approved 'All actions' frame): sections Collect money · Clients · Loans · Savings · Records, each a list row with a round icon, title and one-line purpose; only permitted actions; a closing note names the actions done by the supervisor"
6. **list** (#needs_attention) — title: "Needs attention", items: [Overdue follow-ups, Repayments due today, Documents missing] (render EXACTLY these, in this order — do not rename, add, or drop any)
7. **list** (#waiting_for_approval) — title: "Waiting for approval", description: "items this user submitted, each with who acts next and how long it has waited; a status chip at the end (Pending amber, Activation neutral)"
8. **avatar_row** (#recent_clients) — title: "Recent clients", description: "up to 5 circular client photos (initials fallback) with first names, from the local recently-opened list"
9. **list** (#your_reports) — title: "Your reports", description: "up to 3 pinned reports; each row says 'Works offline' (green icon) or 'Needs network' (cloud-off icon); 'View all' only when more exist"
