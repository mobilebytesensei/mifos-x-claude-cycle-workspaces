# home — partial_failure state — section 3/3

> Composition fragment. Compose into the parent (partial_failure.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
8. **list** (#recent_card) — "Recently opened" (repeated rows; no demo rows for this state) — on_click: { action: open_recent_record, target: clientdetail-groupdetail-centerdetail-loansummary-by-type }
9. **error_state** (#card_error_retry) — "Couldn't load this card" (repeated rows; no demo rows for this state)
