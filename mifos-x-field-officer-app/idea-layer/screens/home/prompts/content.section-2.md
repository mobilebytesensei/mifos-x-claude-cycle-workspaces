# home — content state — section 2/3

> Composition fragment. Compose into the parent (content.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
4. **card** (#work_queue_card) — title: "Work queue", description: "2026-11-28 redesign: compact 56dp list rows (tinted rounded icon square · label · count chip · chevron), NOT tall 2-column tiles — the old tiles were mostly empty space and pushed the queue […truncated]", items: [Checker inbox tasks, Loans awaiting approval, Approved, awaiting disbursal, Clients pending activation, Pending reschedule requests, My unsynced drafts] (render EXACTLY these, in this order — do not rename, add, or drop any)
5. **list** (#meetings_card) "Meetings today" — 2 items: "Centro Arin", "MARIPOSAS MONARCAS" …and 1 more similar cards — on_click: { action: open_meeting_entity, target: centerdetail-groupdetail-by-entitytype }
6. **card** (#portfolio_card) — title: "Portfolio at a glance", subtitle: "1,098 active clients · 60 active loans · MX$1,284,500 outstanding · PAR 7.5%", items: [Active clients, Active loans, Outstanding, Overdue, Loans in arrears, PAR, Savings balance, Groups, Centres] (render EXACTLY these, in this order — do not rename, add, or drop any)
7. **action_grid** (#quick_actions) "Quick actions" — 2 items: "New client", "New group" …and 5 more similar cards
