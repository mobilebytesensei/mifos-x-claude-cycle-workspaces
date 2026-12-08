# signin — validation_error state — section 3/3

> Composition fragment. Compose into the parent (validation_error.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
7. **legal_text** (#consent_text) — text: "By signing in you accept our %1$s and %2$s.", args: ["Terms & Conditions", "Privacy Policy"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
8. **text** (#powered_by) — text: "Powered by Mifos Initiative"
