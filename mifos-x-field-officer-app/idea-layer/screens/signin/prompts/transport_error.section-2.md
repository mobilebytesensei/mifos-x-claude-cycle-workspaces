# signin — transport_error state — section 2/3

> Composition fragment. Compose into the parent (transport_error.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
6. **button** (#login_button) — disabled_when: ["submitting", "locked_out"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: submit, target: submitting }
7. **assist_chip** (#instance_chip) — label: "Server · %1$s", on_click: { action: navigate, target: serverconfig }
8. **legal_text** (#consent_text) — text: "By signing in you accept our %1$s and %2$s.", args: ["Terms & Conditions", "Privacy Policy"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
9. **text** (#powered_by) — text: "Powered by Mifos Initiative"
