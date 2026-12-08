# home — supervisor state — section 2/3

> Composition fragment. Compose into the parent (supervisor.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
4. **list** (#needs_your_action) "Needs your approval" — 2 items: "Collect", "Repayment" …and 6 more similar cards. Each item: top 3 approvals, each with an inline Approve pill; 'View all 12' opens the inbox
5. **action_grid** (#supervisor_actions) "Supervisor actions" — 2 items: "Approve loans", "Activate clients" …and 3 more similar cards. Each item: round icon buttons: Approve loans · Activate clients · Disburse · Branch reports · Transfer clients — each only with its permission
6. **kpi_card** (#branch_today) — title: "Branch today", items: [Collected, PAR30, Officers in field] (render EXACTLY these, in this order — do not rename, add, or drop any)
7. **list** (#branch_reports) "Reports" — 1 items: "Branch collection summary"
