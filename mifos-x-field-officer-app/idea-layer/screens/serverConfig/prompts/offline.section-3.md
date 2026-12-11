# serverConfig — offline state — section 3/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
24. **button** (#open_sync_drafts_button) — label: "Open Sync & Drafts", on_click: { action: open_sync_drafts, target: syncanddrafts }
25. **text_button** (#retry_button) — label: "Retry", on_click: { action: retry_list, target: loading }
