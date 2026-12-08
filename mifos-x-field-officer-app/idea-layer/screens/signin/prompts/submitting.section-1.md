# signin — submitting state — section 1/3

> Composition fragment. Compose into the parent (submitting.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **image** (#logo) — description: "The app icon from app-profile/icons/ — with the Mifos profile the Mifos X mark (square split by a white X into 4 coloured triangles). Never a bank or building icon."
2. **text_block** (#title)
3. **outlined_text_field** (#username_field)
4. **outlined_text_field** (#password_field)
5. **button** (#login_button) — disabled_when: ["submitting", "locked_out"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: submit, target: submitting }
6. **assist_chip** (#instance_chip) — label: "Server · %1$s", on_click: { action: navigate, target: serverconfig }
