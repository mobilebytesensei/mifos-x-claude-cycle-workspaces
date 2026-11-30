# clientList — offline state — section 2/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
4. **panel** (#filter_panel) — description: "Expands under the status chips. Label "Sort by" then a row of single-select chips Name · Account no. · Activation date · External ID; label "Office" then one chip per office present in the loaded rows (multi-select); a Clear filters text button at the end. Tapping the selected sort chip clears the sort (back to server order).", items: [clear_filters] (render EXACTLY these, in this order — do not rename, add, or drop any), visible_when: conditional (filter toggle open) — hide unless this state's demo data shows it
5. **text** (#result_count) — description: "One label-medium line in onSurfaceVariant above the grid: the total when nothing filters, "n of total" while any search, status or office filter is on. Announced politely when it changes."
