---
ui_yaml_sha: fa9bd749194ff63ac948613e9a15b59c801e5eb1ec0ee6e3f21428aba1cdd0b0
design_md_hash: c1e7dbe50f7725a08e0369f4cb0659b8c1e56ac645d128a4c90c66b8618666ef
app_shell_hash: e5bb4b152dae5441268519a05591206fd7d2e32e4eecc0f7a88e13a71939c32d
design_read_hash: b8351b69fe65d3e807e7686d56aa6c004cbea4c5b2bf145c0c7ae38c6ea0aa95
content_hash: 4d3b9292078b8012ea9ae2aa23378e2f4b326979c49842102a0663b0dbc8ca7d

design_read_aesthetic: minimalist-ui
design_read_dials: {variance: 3, motion: 2, density: 6}
aesthetic_variant_override: null
archetype: form

feature: signin
state: submitting
state_visibility: submitting

project_id: '10780096558615730514'
design_system_id: '9551377288795375599'

generated_by: stitch-prompt-build.ts v2.1.0
prompt_template_version: stitch-per-state-v3.1.0
craft_rules_version: v1.5.0
---

# signin — submitting state

> Auto-generated from screens/signin/ui.yaml @ SHA 7239b049a39c1cee
> Stitch DesignSystem: 9551377288795375599
> DO NOT redeclare colors / fonts / spacing — they live in DESIGN.md.

↓↓↓ MOCKUP PROMPT

> This app has NO navigation chrome: no bottom navigation bar, no top app bar, no tabs, no drawer, no FAB. DO NOT invent any. Render ONLY the composition below on a single full-bleed surface.
> Only elements that navigate or perform an action may look tappable (cursor, ripple, pressed state). DO NOT add tap affordances to decorative content — page titles, section headings, avatars, standalone icons, badges, and static labels are NOT interactive.
> The concrete figures below are REALISTIC SAMPLE (demo) data, not fixed values — render believable content of the same KIND and MAGNITUDE (currency amounts, counts, percentages, names, timestamps). Exact reproduction is NOT required; realism and consistency ARE. Never use lorem, generic numbered placeholders, or empty content.
> **EXCEPTION — RENDER VERBATIM, NEVER SUBSTITUTE.** The licence above does NOT apply to any of the following, which must appear EXACTLY as declared, character for character, or be omitted entirely: emergency / crisis / helpline numbers and shortcodes (e.g. 988, 741741) and the ORGANISATION NAMES attached to them · legal, consent, privacy and medical-disclaimer text · medication names and dosages · security codes, auth codes and account identifiers. For these, a plausible substitute is a FABRICATION, not realism: inventing or renaming a crisis line sends a person in danger to something that does not answer. If such a value is absent from the declared data, render the element EMPTY and leave it visibly unresolved — never fill the gap with an invented one.
> **NO INVENTED CLAIMS OR CONTENT.** Render only what the Composition, Layout, Shell and demo data below declare. Do NOT add: rankings or superlatives ("#1", "best", "most trusted"), guarantees or percentages ("100% fit", "zero fee", "on-time guarantee"), certifications, approvals or permits, awards, testimonials or ratings, copyright lines, years or legal entity names, navigation items, footer links, sections, badges or features not listed, and product, vehicle or brand model names not given. If space remains, leave it as calm whitespace; never fill it with invented copy.

## Archetype: form

## Visual treatment (THIS SCREEN'S OWN brief — overrides the form archetype default; honor this hierarchy)
- A calm, confident CREDENTIAL screen for a field worker: generous vertical rhythm, one clear primary action, nothing competing with it. This is the first screen of a banking tool — it should read as trustworthy and quiet, not playful.
- D1 VISUAL SYSTEM (2026-12-08, D2): Google-style Material 3, flat tonal surfaces, indigo #4338CA primary, Outfit type, generous rounding (24dp cards, full-pill 56dp primary button) — the same system as the approved onboarding screens.
- Vertical order (variant C, chosen 8 Dec): a left-aligned 56dp tonal tile with the app icon from app-profile/icons/, the headline 'Sign in', the one-line subtitle '{AppInfo.appDisplayName} · {AppInfo.orgName}' (app-profile/app.yaml identity.app_name · org.name — 'MifosXDroid · Mifos Initiative'; never a tagline), then the two filled pill fields, then the full-width primary Sign in, then a 'Server' section with ONE Home-style list row (tenant 'mifos-bank-1' over host 'apis.mifos.community', chevron). A short legal consent line sits pinned at the bottom, and under it, centred, the small muted credit 'Powered by Mifos Initiative'. No server branding is read.
- WHITE-LABEL (FR-BRAND-01/02): the logo tile, app name and organisation are the PARTNER's product branding from app-profile — any logo shape fits inside the tile with padding (a wide wordmark sits smaller, never stretched), each name stays on one line with ellipsis. 'Powered by Mifos Initiative' is fixed: plain text, never a logo or link, present at every width, never replaced by the partner's name.
- The SERVER LINK is quiet: body-small text in onSurfaceVariant with the tenant in primary and a small chevron — information first, an affordance second; it must never compete with Sign in.
- Wide screens: split layout like the D1 onboarding — the start pane is a tonal panel with the D1 field-officer character (indigo saree, phone and shoulder bag) and the institution name; the end pane holds the form card.
- CLOSED SET — only the listed components and copy: no extra badges, chips, status lines or feature lists (lg: brand panel = mark, app name, one product line; the credit stays under the consent line in the form pane).
- DO NOT add: 'remember me', 'forgot password', 'create account'/'sign up', social or SSO buttons, a QR scanner, an offline-cache banner, an officer/employee ID field, a language picker, or a version footer. None of these exist.
- NO TOP APP BAR and no chrome above the instance chip: no gear, no overflow, no back arrow. This is the unauthenticated gate — there is nowhere to go back to.
- RESPONSIVE: compact is a full-width form; md: a centred card on a tinted ground; lg: two panes (brand panel + card) capped near 1200 wide. Never a phone-width max-w cap without an md:/lg: widening.

## Layout
- type: scrollable_column
- padding: default
- alignment: start
- responsive: any multi-column region MUST be mobile-first and collapse to a single column at narrow/phone widths — never a fixed multi-column grid with no single-column fallback.

## Composition (top → bottom)
1. **image** (#logo) — description: "The app icon from app-profile/icons/ — with the Mifos profile the Mifos X mark (square split by a white X into 4 coloured triangles). Never a bank or building icon."
2. **text_block** (#title)
3. **outlined_text_field** (#username_field)
4. **outlined_text_field** (#password_field)
5. **button** (#login_button) — disabled_when: ["submitting", "locked_out"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: submit, target: submitting }
6. **assist_chip** (#instance_chip) — label: "Server · %1$s", on_click: { action: navigate, target: serverconfig }
7. **legal_text** (#consent_text) — text: "By signing in you accept our %1$s and %2$s.", args: ["Terms & Conditions", "Privacy Policy"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any)
8. **text** (#powered_by) — text: "Powered by Mifos Initiative"
9. **progress_overlay** (#progress_overlay) — description: "Mifos Lottie loading animation (LottieConstants.LOADING_ANIMATION) on a surface @70% scrim that blocks touches, no text. Project-wide convention (NFR-PROG-01/02): this overlay is the app's ONE progress indicator, shown only while data is submitted; loading data is a screen-shaped shimmer — never a full-screen loader, never an M3 linear/circular indicator", renders_states: ["submitting"] (render EXACTLY these 1, in this order — do not rename, reword, add or drop any)

## Visual assets (draw each in its place — RULE-SCREEN-VISUAL-ASSETS-001)
- **illustration** (#signin_band_hero, hero) — The D1 field officer holding her phone with the app open, transparent-feel tonal background; the band / banner / start-pane art of the approved D2 Sign in screens

## State-specific behavior
- Custom state "Submitting" — render per the composition below.

## Content source manifest
- (no demo collections bound for this state)

## Components (vocabulary used in this prompt)
- assist_chip
- button
- image
- legal_text
- outlined_text_field
- progress_overlay
- text
- text_block

## Shell (app-shell resolved for this state)
- This app declares NO bottom navigation, NO top app bar, NO tabs and NO drawer.
- The screen is a single full-bleed surface. Render NO app chrome whatsoever.

## Tokens (design-tokens roles consumed)
- Colors: primary / secondary / surface / on-surface / on-surface-variant / error (M3 standard roles).
- Typography: body-large / title-large (M3 standard roles).
- Spacing: gap.sm / gap.md / gap.lg.
- ALL token references are by name from the uploaded design system — no hex literals, no inline size values.

## Self-Validation Checklist (MANDATORY)

Before returning the rendered mockup, verify ALL of these are true. If any fails, FIX the output and re-render.

- [ ] **Per-state shape:** the render shows ONLY this state ("submitting"). Do not blend multiple states into one mockup.
- [ ] **Realistic content:** every text label and data point is realistic, believable, and consistent with the ILLUSTRATIVE sample content above (this project's own domain). Figures may differ from the samples as long as they are realistic and of the same kind/magnitude — verbatim reproduction is NOT required. NO lorem, NO generic numbered placeholders, NO empty strings.
- [ ] **Token fidelity:** colors come from the uploaded design system (primary/secondary/surface/etc.) by name; spacing comes from declared scale tokens. No invented hex codes, no invented size literals.
- [ ] **Component vocabulary:** every component in the render maps to a named design-system component (Card, FAB, BottomBar, etc.) — no invented or off-system components.
- [ ] **Archetype honored:** the layout follows the "form" archetype skeleton — composition order top → bottom matches the Composition section.
- [ ] **App-shell parity:** if a bottom nav, top app bar, or FAB appears in the render, it matches the resolved shell from the app-shell config. Shell elements are either present-and-consistent OR absent — never partial.
- [ ] **Every affordance leads somewhere:** each button, link, tab and card that LOOKS interactive resolves to a real destination — a route in this project or a section on this page. Nothing is decorative-but-clickable, and nothing points at a page that does not exist.
- [ ] **No em-dashes:** copy you write contains NO em-dash character. Use a colon, a comma, or a full stop instead — including inside <title>, headings, and any separator between a page name and the brand name. Copy quoted in this prompt is reproduced VERBATIM, punctuation included; never reword declared text to satisfy this check.
- [ ] **One shape system:** corner radii come from at most THREE distinct values across the whole render. Do not mix many radii.
- [ ] **Responsive, phone-first (RULE-MOCKUP-RESPONSIVE-001):** design the compact phone layout first, then widen it — Tailwind md: (medium) turns it into two columns or list-detail as the screen spec's tablet layout describes, lg: (expanded) caps content width and adds columns. No fixed-width root and no phone-width max-w cap; a single stacked column at every width is a fail.

If any of these fail and the fix isn't clear → halt rendering and surface "Self-validation failed at: {checkpoint}."

Return ONLY when all 10 checkpoints pass.

↑↑↑ MOCKUP PROMPT
