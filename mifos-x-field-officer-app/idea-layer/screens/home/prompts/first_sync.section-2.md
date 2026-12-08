# home — first_sync state — section 2/3

> Composition fragment. Compose into the parent (first_sync.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
6. **bottom_sheet** (#all_actions_sheet) — title: "All actions", description: "full-height sheet (the approved 'All actions' frame): sections Collect money · Clients · Loans · Savings · Records, each a list row with a round icon, title and one-line purpose; only permitted actions; a closing note names the actions done by the supervisor"
7. **list** (#needs_attention) "Needs attention" — 2 items: "Overdue follow-ups", "Repayments due today" …and 1 more similar cards
8. **list** (#waiting_for_approval) "Waiting for approval" — 2 items: "Business loan ₹30,000 · Lakshmi Devi", "New client · Meena Kumari". Each item: items this user submitted, each with who acts next and how long it has waited; a status chip at the end (Pending amber, Activation neutral)
9. **avatar_row** (#recent_clients) — title: "Recent clients", description: "up to 5 circular client photos (initials fallback) with first names, from the local recently-opened list"
10. **list** (#your_reports) "Your reports" — 2 items: "Collection sheet summary", "Overdue by centre" …and 1 more similar cards. Each item: up to 3 pinned reports; each row says 'Works offline' (green icon) or 'Needs network' (cloud-off icon); 'View all' only when more exist
