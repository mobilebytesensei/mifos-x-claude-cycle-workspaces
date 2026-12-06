# centerList — content state — section 3/3

> Composition fragment. Compose into the parent (content.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
6. **fab** (#create_fab) — description: "Extended floating action button at the bottom end: add icon + 'Create New Center', the same FAB style as the client and group lists.", label: "create", icon: "add", visible_when: conditional (onCreateCenter wired (never a FAB that goes nowhere) and the) — hide unless this state's demo data shows it, on_click: { action: create_center }
