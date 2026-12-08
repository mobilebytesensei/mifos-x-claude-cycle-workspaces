# signin — submitting state — section 3/3

> Composition fragment. Compose into the parent (submitting.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
9. **progress_overlay** (#progress_overlay) — description: "Mifos Lottie loading animation (LottieConstants.LOADING_ANIMATION) on a surface @70% scrim that blocks touches, no text. Project-wide convention (NFR-PROG-01/02): this overlay is the app's ONE progress indicator, shown only while data is submitted; loading data is a screen-shaped shimmer — never a full-screen loader, never an M3 linear/circular indicator", renders_states: ["submitting"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)
