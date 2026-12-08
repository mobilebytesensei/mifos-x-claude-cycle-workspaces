# signin — success state — section 2/3

> Composition fragment. Compose into the parent (success.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
5. **button** (#login_button) — disabled_when: ["submitting", "locked_out"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: submit, target: submitting }
6. **assist_chip** (#instance_chip) — label: "Server · %1$s", on_click: { action: navigate, target: serverconfig }
