# clientList — offline state — section 1/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **banner** (#offline_banner) — title: "offline_body", description: "Full-width tertiary-container strip above the toolbar with a cloud-off icon: the list is the saved copy."
2. **toolbar** (#toolbar) — description: "One row under the shell bar: the search field fills the width (search icon leading, clear icon trailing once text is typed) and the filter toggle icon button sits after it. Hidden in the empty state (there is nothing to search).", items: [search_hint, filters (filter_list)] (render EXACTLY these, in this order — do not rename, add, or drop any)
3. **chip_row** (#status_chips) — description: "ALWAYS visible under the toolbar (not inside the filter panel): a horizontally scrolling row of single-select filter chips "All (8) · Active (7) · Pending (1) · Closed (0)", plus Rejected and Withdrawn only when a loaded row has that status. Each count is the loaded rows that pass the current search and office filter with that status, so a chip predicts what tapping it shows. The selected chip is filled primary-container with a check; All is selected by default. Counts render as plain text "(n)" after the label — never a colour-only badge.", items: [status_all, status_active, status_pending, status_closed, status_rejected, status_withdrawn] (render EXACTLY these, in this order — do not rename, add, or drop any), on_click: { action: status_selected }
