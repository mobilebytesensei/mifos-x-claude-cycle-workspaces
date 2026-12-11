# home — no_meetings state — section 2/3

> Composition fragment. Compose into the parent (no_meetings.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
6. **info_row** (#all_caught_up_row) — description: "one positive line with a green check icon — never an empty box (IA rule 2)", text: "All caught up"
7. **list** (#waiting_for_approval) "Waiting for approval" — 2 items: "Business loan ₹30,000 · Lakshmi Devi", "New client · Meena Kumari". Each item: items this user submitted, each with who acts next and how long it has waited; a status chip at the end (Pending amber, Activation neutral)
8. **avatar_row** (#recent_clients) — title: "Recent clients", description: "up to 5 circular client photos (initials fallback) with first names, from the local recently-opened list"
9. **list** (#your_reports) "Your reports" — 2 items: "Collection sheet summary", "Overdue by centre" …and 1 more similar cards. Each item: up to 3 pinned reports; each row says 'Works offline' (green icon) or 'Needs network' (cloud-off icon); 'View all' only when more exist
10. **extended_fab** (#create_fab) — label: "Create", icon: "add", on_click: { action: open_create, target: all_actions_sheet }
