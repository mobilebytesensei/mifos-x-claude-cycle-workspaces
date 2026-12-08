# signin — submitting state — section 3/3

> Composition fragment. Compose into the parent (submitting.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
8. **progress_overlay** (#progress_overlay) — description: "Mifos Lottie loading animation (LottieConstants.LOADING_ANIMATION) on a surface @70% scrim that blocks touches, no text. Project-wide progress convention: AppProgressIndicatorOverlay over content, AppProgressIndicator (full screen) for whole-screen loading — never an M3 linear/circular indicator", renders_states: ["submitting"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)
