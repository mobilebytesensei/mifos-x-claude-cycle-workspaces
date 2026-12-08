# signin — transport_error state — section 3/3

> Composition fragment. Compose into the parent (transport_error.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
10. **snackbar_host** (#snackbar) — renders_states: ["transport_error", "offline"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
