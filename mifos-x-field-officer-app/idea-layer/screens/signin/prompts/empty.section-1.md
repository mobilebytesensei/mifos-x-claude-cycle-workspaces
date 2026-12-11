# signin — empty state — section 1/3

> Composition fragment. Compose into the parent (empty.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **image** (#logo) — description: "The app icon from app-profile/icons/ — with the Mifos profile the Mifos X mark (square split by a white X into 4 coloured triangles). Never a bank or building icon."
2. **text_block** (#title)
3. **inline_banner** (#signed_out_notice) — text: "Too many wrong passcodes. Sign in again — your unsynced changes are kept.", renders_states: ["empty"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)
4. **outlined_text_field** (#username_field)
5. **outlined_text_field** (#password_field)
