# home — offline state — section 2/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
4. **card** (#work_queue_card) — title: "Work queue", description: "2026-11-28 redesign: compact 56dp list rows (tinted rounded icon square · label · count chip · chevron), NOT tall 2-column tiles — the old tiles were mostly empty space and pushed the queue […truncated]", items: [Checker inbox tasks, Loans awaiting approval, Approved, awaiting disbursal, Clients pending activation, Pending reschedule requests, My unsynced drafts] (render EXACTLY these, in this order — do not rename, add, or drop any)
5. **list** (#meetings_card) — title: "Meetings today"
6. **card** (#portfolio_card) — title: "Portfolio at a glance", subtitle: "1,098 active clients · 60 active loans · MX$1,284,500 outstanding · PAR 7.5%", items: [Active clients, Active loans, Outstanding, Overdue, Loans in arrears, PAR, Savings balance, Groups, Centres] (render EXACTLY these, in this order — do not rename, add, or drop any)
7. **action_grid** (#quick_actions) — title: "Quick actions", items: [New client (person_add), New group (groups), New centre (domain), Collection sheet (fact_check), Run reports (bar_chart), Search (search), Path Tracker (person_pin_circle)] (render EXACTLY these, in this order — do not rename, add, or drop any)
