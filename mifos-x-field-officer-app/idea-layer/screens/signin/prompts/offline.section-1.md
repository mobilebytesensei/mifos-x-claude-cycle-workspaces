# signin — offline state — section 1/3

> Composition fragment. Compose into the parent (offline.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **image** (#logo) — description: "The app icon from app-profile/icons/ — with the Mifos profile the Mifos X mark (square split by a white X into 4 coloured triangles). Never a bank or building icon."
2. **text_block** (#title)
3. **inline_banner** (#offline_notice) — text: "You're offline. Your first sign-in on this device needs a connection.", renders_states: ["offline"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)
4. **outlined_text_field** (#username_field)
5. **outlined_text_field** (#password_field)
