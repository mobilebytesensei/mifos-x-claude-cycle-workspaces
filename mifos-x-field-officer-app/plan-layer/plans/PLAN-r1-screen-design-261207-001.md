# Release 1 screen design: one feature at a time

**Date:** 2026-12-07 · **Epic:** MIFOSAC-824 · **Replaces:** the single design story MIFOSAC-830 and the spec story
MIFOSAC-807, which become umbrellas · **Status:** tickets created 7 Dec (MIFOSAC-857…876), D2a added 8 Dec (MIFOSAC-877); design direction final (MIFOSAC-803); D1 merged, D2 / D2a / D3 / D4 approved 8 Dec, D5 approved 9 Dec (tickets close when merged); app name stays MifosXDroid; one progress indicator (Mifos overlay on submit, screen-shaped shimmer for loading); next: D6

## Decisions this plan builds on

- **Navigation and permissions:** [`RESEARCH-navigation-ia-261207-001.md`](RESEARCH-navigation-ia-261207-001.md),
  approved 7 Dec.
  - Five sections: Home · Clients · Collect · Inbox · Reports.
  - Hide, never disable.
  - A small sync icon, with details on tap.
  - Create opens a full-screen sheet.
- **Visual direction:** chosen 7 Dec. Stitch project *Mifos Field Operations App* ("Clean M3 option 1, Next stop
  card with map"), [https://stitch.google.com/projects/7827654798820675169](https://stitch.google.com/projects/7827654798820675169).
  - Google-style Material 3: flat tonal surfaces, M3 list items, a search bar with the sync icon and avatar inside,
    a pill navigation bar, an extended FAB.
  - The app's own palette: indigo `#4338CA`, amber accent, emerald for money in. Outfit type.
  - Its five screens are the reference for every ticket below: Home (field officer), Collect, All actions,
    Supervisor home, design system.

## How the tickets work

- **One ticket per feature, designed and reviewed on its own.** Work goes top to bottom: finish one, review it,
  then start the next. A ticket is done when its screens are in the Stitch project and the content has been approved.
- **Each ticket proposes the content up front**, covering the screens, what each shows, who sees it (permission
  codes), the actions and the states (loading, empty, offline, error). Review changes the proposal first, then the
  design.
- **Independent by default.** When two features need each other (for example, repayment opens from both the
  client profile and the collection sheet), the shared part is designed once in the earlier ticket and referenced
  by the later one. If a review shows two tickets are really one, they're merged and this file is updated.
- **Each design ticket blocks its build story** (MIFOSAC-831…840). It is *Related* to the redesign story for the same
  screens (MIFOSAC-811…823).
- **Every screen follows the same rules:**
  - Only permitted content and actions appear.
  - Amounts are in the tenant's currency.
  - Offline behaviour is stated.
  - The four standard states (loading, empty, error, no network) use the shared components.
  - Phone and tablet layouts are both designed.

## Order, timing and effort

Designs must be approved before the build week that needs them. The build weeks come from the December plan.

| # | Jira | Feature | Build story | Approve by | Hours |
|---|---|---|---|---|---:|
| D1 | [MIFOSAC-857](https://mifosforge.jira.com/browse/MIFOSAC-857) | Onboarding, per platform ✅ approved and merged 7 Dec (#2715) | 831 | 8 Dec | 2 |
| D2 | [MIFOSAC-858](https://mifosforge.jira.com/browse/MIFOSAC-858) | Sign-in, server and first-run download ✅ approved 8 Dec (variant C) | 831 | 9 Dec | 3 |
| D2a | [MIFOSAC-877](https://mifosforge.jira.com/browse/MIFOSAC-877) | Server configuration: your own servers, then demo instances ✅ approved 8 Dec | 831 | 9 Dec | 2 |
| D3 | [MIFOSAC-859](https://mifosforge.jira.com/browse/MIFOSAC-859) | App lock: passcode, fingerprint / face unlock, auto-lock ✅ approved 8 Dec | 728, 730, 433 | 9 Dec | 2 |
| D4 | [MIFOSAC-860](https://mifosforge.jira.com/browse/MIFOSAC-860) | App shell and Home (finalise all roles, tablet, avatar menu) ✅ approved 8 Dec | 831 | 9 Dec | 2 |
| D5 | [MIFOSAC-861](https://mifosforge.jira.com/browse/MIFOSAC-861) | Global search ✅ approved 9 Dec | 831 | 10 Dec | 2 |
| D6 | [MIFOSAC-862](https://mifosforge.jira.com/browse/MIFOSAC-862) | Sync & offline panel | 831 | 10 Dec | 2 |
| D7 | [MIFOSAC-863](https://mifosforge.jira.com/browse/MIFOSAC-863) | Create sheet and All actions | 831 | 10 Dec | 1 |
| D8 | [MIFOSAC-864](https://mifosforge.jira.com/browse/MIFOSAC-864) | Clients directory (Clients · Groups · Centres) | 832, 833 | 11 Dec | 3 |
| D9 | [MIFOSAC-865](https://mifosforge.jira.com/browse/MIFOSAC-865) | Client profile | 832 | 12 Dec | 3 |
| D10 | [MIFOSAC-866](https://mifosforge.jira.com/browse/MIFOSAC-866) | Create and edit client | 832 | 12 Dec | 3 |
| D11 | [MIFOSAC-867](https://mifosforge.jira.com/browse/MIFOSAC-867) | Group and centre detail | 833 | 13 Dec | 2 |
| D12 | [MIFOSAC-868](https://mifosforge.jira.com/browse/MIFOSAC-868) | Collect: today's route and map | 837 | 15 Dec | 2 |
| D13 | [MIFOSAC-869](https://mifosforge.jira.com/browse/MIFOSAC-869) | Collection sheet and attendance | 837 | 16 Dec | 3 |
| D14 | [MIFOSAC-870](https://mifosforge.jira.com/browse/MIFOSAC-870) | Loan repayment | 835 | 16 Dec | 2 |
| D15 | [MIFOSAC-871](https://mifosforge.jira.com/browse/MIFOSAC-871) | Loan application | 834 | 17 Dec | 4 |
| D16 | [MIFOSAC-872](https://mifosforge.jira.com/browse/MIFOSAC-872) | Loan account and servicing | 835 | 18 Dec | 3 |
| D17 | [MIFOSAC-873](https://mifosforge.jira.com/browse/MIFOSAC-873) | Savings: open, deposit, account | 836 | 19 Dec | 3 |
| D18 | [MIFOSAC-874](https://mifosforge.jira.com/browse/MIFOSAC-874) | Notes and documents with camera | 838 | 22 Dec | 2 |
| D19 | [MIFOSAC-875](https://mifosforge.jira.com/browse/MIFOSAC-875) | Inbox: waiting for approval | 840 | 23 Dec | 2 |
| D20 | [MIFOSAC-876](https://mifosforge.jira.com/browse/MIFOSAC-876) | Reports | 839 | 23 Dec | 2 |
| | | **Total** | | | **50** |

The 50 hours replace the earlier 32 hours for MIFOSAC-830 (20) and MIFOSAC-807 (12). The difference is the content
specification and the review round each feature now gets. The December total moves from 335 to 353 hours for design, plus the app-lock build (below).
D2a (2h) was split out of D2 on 8 Dec, so server configuration gets its own content proposal and review.

## The tickets

### D1 · [MIFOSAC-857] Onboarding, per platform
- **Screens:**
  - Welcome and 3–4 short intro pages, then the permission requests the platform needs, then the hand-off to sign-in.
  - Each platform gets its own set, because each solves a different problem.
- **Content (one line of text and one illustration per page; skip on every page; shown once):**

  | Platform | Intro pages |
  |---|---|
  | **Android / iOS** (field work) | 1 "Work anywhere, even offline: collect, register and record in villages without signal; everything syncs later." · 2 "Your day, planned: today's meetings, route and distance, who's due and who's overdue." · 3 "Capture on the spot: KYC, photos and documents with the camera." · 4 "Only what your role needs: you see the actions you're allowed to do." |
  | **Desktop** (branch office) | 1 "Your branch at a glance: approvals, portfolio and collections on a big screen." · 2 "Review and approve faster: everything waiting for you in one inbox." · 3 "Works offline too, and syncs when connected." |
  | **Web** (no install) | 1 "Open from any browser, nothing to install." · 2 "Approvals, clients and reports for your role." · 3 "Use the mobile app for field collection and offline work" (with app store links). |

- **Permission requests (just-in-time, each with a one-line reason; never a wall of system prompts):**
  - **Android / iOS:** location (route and distance) · camera (KYC and documents) · notifications (approvals and
    sync).
  - **Desktop:** notifications only.
  - **Web:** none at onboarding; notifications are offered later in Settings.
- **Shown only with:** everyone, before sign-in, the first time on each device. The institution's branding (logo,
  name, colours) replaces the defaults when the server provides them.
- **Actions:** Next · Skip · Get started · Allow / Not now for each permission.
- **States:** a declined permission shows how to enable it later, and the feature still works without it (e.g. the
  route list without the map distance) · returning user (onboarding skipped).
- **Motion (Lottie):** every hero illustration is a Lottie animation, rendered with **Compottie** (already in the app
  for `ScreenStateVisual.Lottie`), so one file plays on Android, iOS, desktop and web.

  | Page | Motion (loop 3–5 s, calm) |
  |---|---|
  | Offline | The cloud bobs gently; the sync arrows turn once; a small "saved" tick pops on the phone |
  | Day planned | The scooter rides the dotted route; the 3 pins drop in one by one; "3.4 km" fades in |
  | Capture | The camera frame focuses on the ID card, a soft shutter flash, then a green check |
  | Role | The action bubbles float in one by one around the officer; the shield pulses once |
  | Permissions | Each "Allow" morphs into a check when granted |

  - **Between pages:** Material 3 shared-axis horizontal transition. The illustration moves slightly slower than
    the text (parallax). The page dots stretch to the active page.
  - **Rules:**
    - Plays when the page appears and pauses when it leaves.
    - With *reduce motion* on (system setting), shows the static key frame (the Stitch illustration) instead.
    - Each file is at most 150 KB and is stored as `files/onboarding/{page}.json` in composeResources.
    - No sound.
  - **How they are made:** the Stitch illustration is the key frame. Each animation is the illustration's vector
    layers with the moving parts (cloud, arrows, scooter, pins, frame, bubbles, checks) animated as separate
    layers. Simple overlays (arrows, pins, checks, shutter) can be built directly as Lottie shapes; character
    motion uses the exported vectors.
  - **Build effort:** about 6h for the 5 animations, under MIFOSAC-831.
- **Privacy page (added 7 Dec, in D1 scope):** the shipped onboarding ends with a privacy-consent page, and the
  new flow keeps it. It stays in D1 because it is the same first-run flow and the same module, and it is the page
  that marks onboarding done. Splitting it out would ship a gap in consent.
  - **Flow:** intro pages → Before you start (device permissions) → **Your privacy** → sign-in.
  - **Content (unchanged from the shipped behaviour, redesigned in the new style):**
    - Two switches, both **off** by default: *Share usage analytics* and *Send crash reports*, each with a
      one-line description.
    - The note "Nothing about your clients, loans or savings is ever sent."
    - The agreement line with in-app links: "By using our service you accept our Terms & Conditions and Privacy
      Policy."
    - "You can change this later in Settings."
    - The link "Connect to your Mifos instance".
  - **Actions:** two equally visible buttons, **Allow and get started** (filled) and **Continue without sharing**
    (outlined; it reads *Continue with my choices* when a switch is on). Both save the choices exactly as shown,
    mark onboarding done, and open sign-in.
  - **States:** saving (buttons disabled) · save failed (inline error, buttons re-enabled, nothing treated as
    consent).
  - **Platforms:** the same page on mobile, desktop and web, in the D1 visual system.
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-811 · **Week:** fo-1.0-w1 · **Estimate:** 2h (+1h privacy page)

- **Done.** Built and merged 7 Dec in [openMF/mifos-x-field-officer-app#2715](https://github.com/openMF/mifos-x-field-officer-app/pull/2715)
  (`ec8e0fb`), all checks green, checked on a physical Android device; MIFOSAC-857 closed 8 Dec.
- **Approved 7 Dec 2026.** 13 screens in the Stitch project [*Mifos Field Operations App*](https://stitch.google.com/projects/7827654798820675169):

  | Platform | Screens |
  |---|---|
  | Mobile | Onboarding 1 — Offline · Onboarding 2 — Planned · Onboarding 3 — Capture · Onboarding 4 — Role · Onboarding 5 — Permissions |
  | Desktop | Desktop Onboarding (step 1) · Desktop Onboarding — Step 2 · Desktop Onboarding — Step 3 · Step 3 (Allowed) · Step 3 (Declined) |
  | Web | Web Onboarding (step 1) · Web Onboarding — Step 2 · Web Onboarding — Step 3 |

  - **Visual system established here and reused by later tickets:**
    - One illustration character: a woman field officer in an indigo saree with a phone and shoulder bag.
    - Warm, flat editorial style in the brand palette, on soft tonal backgrounds.
    - Mobile: the illustration hero fills about 57% of the screen.
    - Wide screens: split layout with the illustration left and content right, a 1–2–3 stepper, a 40sp headline,
      and Back / Next at the bottom right.
  - **Fixed during review:**
    - First pass: clip-art icons in grey boxes, small boxed illustrations with an empty band, tiny text.
    - Web: a generic dashboard illustration, then cropped bubbles.
    - Desktop step 3: the character was missing.

### D2 · [MIFOSAC-858] Sign-in, server and first-run download
- **Screens:** Sign in · First-run "Get ready for offline". (Choosing or adding a server is D2a; the passcode and
  biometric setup that follows is D3.)
- **Design direction (8 Dec):** three variants generated in the Home/Collect visual language (A Card · B Route ·
  C List); the operator chose **C** — left-aligned logo tile, "Sign in", "Mifos X Field Officer · Mifos Initiative",
  filled pill fields, the Sign in pill, and a "Server" section with one Home-style list row. The app name,
  organization and logo come from `app-profile/app.yaml` (`store.title`, `org.name`, `icons/`), not from server
  branding.
- **Returning officer → Unlock, never sign-in (8 Dec, operator):** with a stored session the app always opens a clean
  Unlock screen — avatar, "Welcome back, {name}", ONE platform-native unlock (Android fingerprint/face · iOS Face ID
  / Touch ID · macOS Touch ID · Windows Hello · web passkey), "Use passcode instead", and "Not {name}? Sign in with
  another account" as the only way back to the form. That screen is D3's lock screen (MIFOSAC-859), designed now;
  sign-in's `biometric_ready` and `offline_passcode` states move there. Sign-in keeps: empty, signing in, field
  error, rejected, locked, offline (first sign-in).
- **Content:**
  - Sign in shows the app icon tile, "Sign in" and "{app name} · {organization}" from `app-profile/app.yaml`
    (variant C; no server branding is read), plus username and password.
  - "Server" is a section with one list row: the tenant over the host, with a chevron. It opens the D2a server
    screen.
  - The first run downloads the officer's offices, clients, today's meetings, products and their permissions, with
    a progress bar and the size.
- **Shown only with:** everyone.
- **Actions:** Sign in · Change server · Download now / Later. Then continue to D3.
- **States:** wrong password · account locked · no network at sign-in (offline sign-in with the passcode only after
  a first online sign-in) · download paused or resumed.
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-811 · **Week:** fo-1.0-w1 · **Estimate:** 3h

### D2a · [MIFOSAC-877] Server configuration: demo instances and your own servers
- **Why its own ticket (8 Dec):** anyone should be able to try the app on a published demo instance, and an
  institution should be able to add its own Mifos X server and use it. Today the app caches the published
  instances (with demo sign-ins per role) but keeps only one current server; there is no saved list of your own.
- **Screens:** Servers (the list) · Add or edit server · Demo sign-ins for an instance · Switch server confirmation.
- **Content:**
  - Two sections, **your own servers first** (review, 8 Dec): demo instances are secondary.
    - **Your servers:** the ones added on this device, directly under *In use*, followed by *Add server*.
    - **Try a demo:** the published list, kept on the device so it works offline, in a quieter style below *Add
      server*. Collapsed to one row ("Try a demo · 2 instances") while the officer has servers of their own;
      expanded only when they have none. Each row shows the name, host, tenant and the roles you can try.
  - The server in use is marked *In use*, with the signed-in user's name.
  - Loading uses the Mifos Lottie loader, not skeleton rows.
  - **Add server:** name, server URL (https by default), tenant ID. Port and API path sit under *Advanced* with the
    usual defaults. *Test connection* checks that the server answers as Mifos X and the tenant exists before Save
    is enabled. On phones it is a full-screen sheet (review, 8 Dec): close × · *Add server* · *Save* in the header,
    no bottom buttons. On tablets and wider it is a centred dialog with the same header.
  - **Demo instance:** *Try as {role}* (field officer, supervisor, …) fills the published demo sign-in for that role.
- **Shown only with:** everyone. Opened from the *Server* link on sign-in (D2) and from Settings › Server. No
  permission code is needed; it is used before sign-in.
- **Actions:** Use this server · Add server · Test connection · Save · Edit · Delete (your own servers only, with
  confirmation) · Try as {role}.
- **States:**
  - Loading · offline (the saved demo list with its last-updated time) · no servers of your own yet (empty, with
    Add server).
  - Test connection failed: unreachable · certificate problem · not a Mifos X server · tenant not found. Duplicate
    server.
  - Switching while signed in: confirm that you will be signed out. Changes not yet synced block the switch until
    they sync or are discarded on purpose.
  - An `http` address is allowed only with a clear warning. Passwords for your own servers are never saved.
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-811 · **Week:** fo-1.0-w1 · **Estimate:** 2h

### D3 · [MIFOSAC-859] App lock: passcode, fingerprint / face unlock, auto-lock
- **Screens:** Set passcode (create and confirm) · Turn on fingerprint or face unlock · Lock screen · Wrong
  passcode / too many attempts · Forgot passcode · Settings › Security (auto-lock timer, biometric on or off).
- **Content:**
  - The unlock method follows the platform. The lock screen shows the institution's logo, the user's name and
    avatar, and "Unlock with fingerprint / face", with "Use passcode" as the fallback. It never shows any client or
    account data.

    | Platform | Unlock method |
    |---|---|
    | Android | Fingerprint or face via the system biometric prompt |
    | iOS | Face ID or Touch ID |
    | macOS desktop | Touch ID |
    | Windows desktop | Windows Hello |
    | Web | The device's platform authenticator (passkey-style) where available, else the passcode |

  - Settings show the auto-lock timer and the unlock method.
- **When the app locks:**
  - When it has been in the background for more than **5 seconds** and the user comes back: switched app on
    phone, minimised or unfocused window on desktop, hidden browser tab on web.
  - After a period of inactivity while open (default 5 minutes).
  - On every cold start.
  - The institution can set a stricter policy, which the user can't loosen.
- **Privacy:**
  - App content is hidden in the app switcher and recent-apps preview (blurred cover on iOS, secure window on
    Android).
  - Screenshots of sensitive screens are blocked on Android.
- **Shown only with:** everyone after sign-in. Passcode is required. Biometric is offered only when the device has
  it enrolled, and can be turned off. `BYPASS_TWOFACTOR` doesn't bypass the app lock.
- **Actions:** set or change passcode · turn biometric on or off · choose auto-lock timer (immediately, 5 s, 30 s,
  1 min, 5 min, within the policy) · unlock · forgot passcode.
- **States:**
  - Wrong passcode, with attempts left.
  - After 5 wrong attempts the user is signed out and must sign in fully. Downloaded data stays encrypted, and
    pending changes are kept for after sign-in.
  - Biometric changed on the device: passcode required, then biometric is re-offered.
  - Unlock works offline.
- **Build:** MIFOSAC-728 (biometric login), MIFOSAC-730 (session timeout and re-auth), MIFOSAC-433 (passcode library
  migration); passcode hashing is MIFOSAC-718 · **Redesign:** MIFOSAC-811 · **Week:** fo-1.0-w1 · **Estimate:** 2h

### D4 · [MIFOSAC-860] App shell and Home, finalised for every role
- **Screens:**
  - Home for the field officer, supervisor and report viewer (the first two exist).
  - Tablet Home with the navigation rail.
  - Avatar menu: profile, settings, offline & sync, help, sign out.
- **Content:** Home modules exactly as approved. Next stop · Your actions (permitted only) · Needs attention ·
  Waiting for approval · Recent clients · Your reports. For a read-only user: Find a client and Reports.
- **Shown only with:** each module's permission gate from the research doc. The navigation sections are derived
  from permissions.
- **Actions:** Start collection · Directions · each action button · open items · More.
- **States:** no meetings today · nothing needs attention (a short positive line, not an empty box) · first sync
  still running.
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-812 · **Week:** fo-1.0-w1 · **Estimate:** 2h
- **Content proposal (8 Dec, for review):** what exists and what D4 adds. The two existing Stitch frames ("Home",
  "Supervisor Home") are kept as they are; D4 designs the rest around them.
  - **Field officer Home (exists, unchanged):** search bar with the sync icon and avatar inside · "Tue 6 Dec ·
    3 meetings · ₹1,24,500 due" · *Next stop* card (centre, time, distance, amount due, clients; Start collection ·
    Directions) · *Your actions*: up to 8 permitted round actions + *More* (opens All actions) · *Needs attention*:
    overdue follow-ups, repayments due today, documents missing · *Waiting for approval*: items I submitted, with
    who acts next · recent clients · *Your reports*, each marked "Works offline" or "Needs network". Navigation:
    Home · Clients · Collect · Inbox · Reports, extended *Create* FAB.
  - **Supervisor Home (exists, unchanged):** *Needs your action* (top 3 approvals, View all 12, Approve) · supervisor
    actions (approve loans, activate clients, disburse, branch reports, transfer clients) · branch numbers
    (collected %, PAR30, officers in the field) · branch reports. Navigation: Home · Clients · Inbox · Reports.
  - **Report viewer Home (new):** read-only user (READ_CLIENT + reports). *Find a client* search with recent clients,
    then *Your reports* (up to 3 pinned, with View all). Navigation: Home · Clients · Reports. No Create button, no
    Collect, no Inbox — hidden, never disabled.
  - **Tablet and desktop (new):** a navigation rail with labels and the Create FAB at the top (tablet, 600–1239dp);
    a navigation drawer at 1240dp and wider. Home flows into two columns: left *Next stop* and *Your actions*;
    right *Needs attention*, *Waiting for approval*, recent clients and reports. Supervisor and report viewer
    follow the same rule.
  - **Avatar menu (new):** tapping the avatar in the search bar opens a menu headed by the officer's name and
    "username · office · tenant": Profile · Settings · Offline & sync · Path tracking · Help · Sign out (Sign out
    opens the existing keep-or-clear dialog). Path tracking shows only where the build has it.
  - **States (new):**
    - *No meetings today* — the Next stop card becomes one line: "No meetings today" with the next meeting's day
      (permission present, no data: the module stays, rule 3).
    - *Nothing needs attention* — Needs attention becomes one positive line: "All caught up".
    - *First sync still running* — one slim row under the search bar: "Getting your data ready · 52 of 124 clients"
      with a thin progress line; tapping it opens Offline sync. Modules fill in as data arrives.
    - *Sync failed* — the one Home alert the IA allows: a single line with Retry, until resolved.
    - *Loading* is a Home-shaped shimmer (the Mifos overlay is only for submitting); *offline* changes only the sync
      icon (amber), Home shows cached data.
  - **Open question:** Home stays the six-module stack the approved frame shows (the 7 Dec "too empty" round
    added it) rather than the earlier three-item Home. D4 keeps it unless the review says otherwise.

### D5 · [MIFOSAC-861] Global search
- **Screens:** Search (suggestions and recent searches) · Results grouped by type · No results.
- **Content:**
  - One field searching clients, groups, centres, loans and savings.
  - Scope chips appear only for the types the user can read.
  - Each result shows name, account number, office and status chip.
  - Recent searches and recently opened records appear before typing.
- **Shown only with:** `READ_CLIENT`, `READ_GROUP`, `READ_CENTER`, `READ_LOAN`, `READ_SAVINGSACCOUNT`, one chip per
  type.
- **Actions:** open a result · filter by type · clear recent.
- **States:** offline (searches downloaded data, with an "offline results" note) · no results · searching.
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-812 · **Week:** fo-1.0-w1 · **Estimate:** 2h
- **Content proposal (8 Dec, for review):** the as-built screen is imported (`screens/search`, from
  `feature/home/search`). Today it is a primary-colour top bar, a text field you must submit, four filter chips, an
  Exact match checkbox, a plain list (description over the raw type) and a + FAB for create. D5 replaces it:
  - **Opening:** tapping Home's search bar opens Search with the field focused and the keyboard up (M3 search view,
    full screen on phones). Back or the arrow returns to Home.
  - **Before typing:** *Recent searches* (last 5, each removable, Clear all) and *Recently opened* (last 5 records
    the officer opened, with a type icon). Nothing else.
  - **Type chips:** All · Clients · Groups · Centres · Loans · Savings — only the types the user can read
    (`READ_CLIENT`, `READ_GROUP`, `READ_CENTER`, `READ_LOAN`, `READ_SAVINGSACCOUNT`); no chips when only one type is
    readable. Centres is new (results already open centre detail).
  - **Searching:** starts after 2 characters and a short pause, as well as on the keyboard Search key (today it
    waits for Submit). Results from data on the device show at once; server results join when they arrive. While
    waiting, result-shaped shimmer rows.
  - **Results grouped by type** with a header and count ("Clients · 4"), up to 3 rows per group and "See all 4"
    (selects that chip). Each row: initials or type icon · name · account number · the parent (the client for a
    loan or savings account, the centre for a group) · status chip (Active, Pending, Closed). Fineract's search
    response has no office, so rows show the parent instead; office shows only for records already on the device.
  - **Removed:** the Exact match checkbox (rarely useful; quotes are not supported by the API, so it simply goes)
    and the + create FAB (Create lives on Home and All actions, D7).
  - **States:** no results ("No matches for 'xyz'" + "Search all types" when a chip is selected) · offline (searches
    data on the device, with one line "Offline · results from this device") · server error (device results stay,
    one line with Retry) · no readable type at all (the search bar is not shown on Home, so the screen is never
    reached).
  - **Tablet and wide:** the same screen in a 720dp column with the navigation rail or drawer still visible; never a
    phone column in a wide canvas.
  - **Decided (operator, 8 Dec):** search as you type after 2 characters · Exact match dropped · create FAB dropped
    from Search.

### D6 · [MIFOSAC-862] Sync & offline panel
- **Screens:** The sync icon's five states · the "Sync & offline" bottom sheet · Download for offline (choose
  centres and dates) · Conflict ("changed on the server").
- **Content:**
  - Status and last sync time.
  - The waiting changes, each queued, syncing or failed, with Retry.
  - Sync now, and Download today with the last download time and size.
  - Storage used.
- **Shown only with:** everyone. Download choices are limited to the user's offices and centres.
- **Actions:** Sync now · Retry · Discard a failed change (with confirmation) · Download · Keep mine / Use server
  version.
- **States:** offline · syncing · all synced · failed · low storage.
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-812 · **Week:** fo-1.0-w1 · **Estimate:** 2h

### D7 · [MIFOSAC-863] Create sheet and All actions
- **Screens:** Create (full-screen sheet) · All actions (exists; finalise) · Choose a client first (picker).
- **Content:** Actions grouped as Collect money · Clients · Loans · Savings · Records. Each shows an icon, a name and
  a one-line hint. The footer says who handles approvals.
- **Shown only with:** each action's own permission. Groups with nothing permitted are removed.
- **Actions:** each create or record action. Actions that need a client open the picker first.
- **States:** offline (the action is saved and synced later; the note is shown).
- **Build:** MIFOSAC-831 · **Redesign:** MIFOSAC-812 · **Week:** fo-1.0-w1 · **Estimate:** 1h

### D8 · [MIFOSAC-864] Clients directory (Clients · Groups · Centres)
- **Screens:** Directory with scope tabs · Filter sheet · Tablet list-detail.
- **Content:**
  - Each row shows photo or initials, name, account number, centre and group, a status chip and the outstanding
    loan amount.
  - Filters: status (Active, Pending, Closed), office, centre, "my clients".
  - Groups and centres rows show member count, meeting day and time, and status.
- **Shown only with:**
  - Clients needs `READ_CLIENT`; Groups needs `READ_GROUP`; Centres needs `READ_CENTER`.
  - With one scope, no tabs are shown.
  - New client needs `CREATE_CLIENT`.
- **Actions:** open · search within list · filter · New (permitted types only).
- **States:** offline (downloaded clients only, marked) · no clients yet · pending sync (clock icon on new rows).
- **Build:** MIFOSAC-832, MIFOSAC-833 · **Redesign:** MIFOSAC-813, MIFOSAC-816 · **Week:** fo-1.0-w1 · **Estimate:** 3h

### D9 · [MIFOSAC-865] Client profile
- **Screens:** Profile (overview) · Accounts tab · Details tab · Notes and documents tab.
- **Content:**
  - Header: photo, name, status, account number, centre and group, field officer.
  - Quick actions (permitted only): Repay, Deposit, New loan, Add note, Documents.
  - Accounts: loans with outstanding amount, next due and progress; savings and deposits with balance.
  - Details: identifiers, address, family, data tables.
  - "Waiting for approval" items for this client, and who acts next.
- **Shown only with:**
  - `READ_CLIENT`; each tab needs its read code (`READ_CLIENTIDENTIFIER`, `READ_ADDRESS`, `READ_DATATABLE`,
    `READ_CLIENTNOTE`, `READ_DOCUMENT`).
  - Each quick action needs its code.
- **Actions:** the quick actions · edit · close (`CLOSE_CLIENT`) · reactivate (`REACTIVATE_CLIENT`) · call · directions.
- **States:** pending activation (shows who activates) · closed · offline (last downloaded, with the time).
- **Build:** MIFOSAC-832 · **Redesign:** MIFOSAC-813, MIFOSAC-815 · **Week:** fo-1.0-w1 · **Estimate:** 3h

### D10 · [MIFOSAC-866] Create and edit client
- **Screens:** New client in steps (basic details → KYC identifiers → address → family → photo → review) · Edit
  client · Submitted.
- **Content:**
  - Only the fields the tenant requires, plus optional ones collapsed.
  - Office, staff, centre and group are prefilled from context.
  - Camera capture for the photo and ID documents.
  - The review step lists everything before submit.
- **Shown only with:**
  - `CREATE_CLIENT` / `UPDATE_CLIENT`; identifiers need `CREATE_CLIENTIDENTIFIER`; photo needs `CREATE_CLIENTIMAGE`;
    address needs `CREATE_ADDRESS`; family needs `CREATE_FAMILYMEMBERS`.
  - Each step appears only with its code.
- **Actions:** next · back · save draft · submit · take photo.
- **States:** validation errors inline · saved offline ("will sync") · submitted, waiting for activation by the supervisor.
- **Build:** MIFOSAC-832 · **Redesign:** MIFOSAC-814 · **Week:** fo-1.0-w1 · **Estimate:** 3h

### D11 · [MIFOSAC-867] Group and centre detail
- **Screens:** Centre detail · Group detail · Members · Meeting schedule.
- **Content:**
  - Centre: next meeting, meeting day and place (map), groups, total due today, collection history.
  - Group: members with roles (leader), loans and savings totals, group notes.
- **Shown only with:** `READ_CENTER` / `READ_GROUP`. Group notes need `READ_GROUPNOTE` / `CREATE_GROUPNOTE`. Meetings
  need `READ_CALENDAR`.
- **Actions:** Start collection (if Collect is permitted) · directions · add group note · open member.
- **States:** pending group or centre (who activates) · no meeting scheduled · offline.
- **Build:** MIFOSAC-833 · **Redesign:** MIFOSAC-816 · **Week:** fo-1.0-w2 · **Estimate:** 2h

### D12 · [MIFOSAC-868] Collect: today's route and map
- **Screens:** Collect list · Collect map (exists; finalise) · Stop details sheet.
- **Content:**
  - Today's stops in route order, with time, distance, clients and amount, and a status (collected, partly, not yet,
    overdue).
  - Route total and progress.
  - Filters: All, Not yet, Overdue.
- **Shown only with:** the Collect section (`READ_COLLECTIONSHEET`, `REPAYMENT_LOAN` or `DEPOSIT_SAVINGSACCOUNT`).
- **Actions:** Start collection · Directions · Call group leader · switch list and map.
- **States:** offline (the map tiles may be missing, so the list is always available) · no meetings today · route not set.
- **Build:** MIFOSAC-837 · **Redesign:** MIFOSAC-820 · **Week:** fo-1.0-w2 · **Estimate:** 2h

### D13 · [MIFOSAC-869] Collection sheet and attendance
- **Screens:** Collection sheet for one meeting · Member entry · Summary and submit · Submitted.
- **Content:**
  - Header: centre, date, collected of expected, present of total.
  - Members grouped by group, each with attendance, loan due vs collected and savings due vs collected.
  - "Mark all paid". Short payments are highlighted.
  - The summary shows totals by type and cash in hand.
- **Shown only with:** `READ_COLLECTIONSHEET`, `SAVE_COLLECTIONSHEET` / `SAVECOLLECTIONSHEET_CENTER` /
  `SAVECOLLECTIONSHEET_GROUP`, `SAVEORUPDATEATTENDANCE_MEETING`. Savings columns appear only with
  `DEPOSIT_SAVINGSACCOUNT`.
- **Actions:** mark present or absent · edit amount · mark all paid · submit · print or share receipt.
- **States:** offline (saved on the phone, synced later; this is the main offline flow) · partially collected ·
  submitted · sync failed.
- **Build:** MIFOSAC-837 · **Redesign:** MIFOSAC-820 · **Week:** fo-1.0-w2 · **Estimate:** 3h

### D14 · [MIFOSAC-870] Loan repayment
- **Screens:** Repayment · Confirm · Receipt.
- **Content:**
  - Loan summary: outstanding, overdue, next instalment.
  - A large amount field with Due / Full / Other chips, payment type, date and note.
  - The receipt shows the new outstanding amount.
- **Shown only with:** `REPAYMENT_LOAN`. Opens from client profile, loan account, collection sheet and Your actions.
- **Actions:** collect · change payment type · share receipt.
- **States:** offline (receipt marked "not synced yet") · amount over outstanding · back-dated payment rules.
- **Build:** MIFOSAC-835 · **Redesign:** MIFOSAC-818 · **Week:** fo-1.0-w2 · **Estimate:** 2h

### D15 · [MIFOSAC-871] Loan application
- **Screens:** Choose product · Terms (amount, tenure, purpose) with an instant schedule preview · Collateral ·
  Guarantors · Charges · Documents · Review and submit · Submitted.
- **Content:**
  - Product limits shown next to each field.
  - The schedule preview updates live.
  - The "submitted" screen says who approves next (supervisor) and when it can be disbursed.
- **Shown only with:**
  - `CREATE_LOAN`.
  - Collateral needs `CREATE_COLLATERAL`; guarantors need `CREATE_GUARANTOR`; charges need `CREATE_LOANCHARGE`;
    documents need `CREATE_DOCUMENT`.
  - Group/JLG loans appear only with group permissions.
- **Actions:** next · back · save draft · submit.
- **States:** outside product limits · saved offline · submitted, waiting for approval.
- **Build:** MIFOSAC-834 · **Redesign:** MIFOSAC-817 · **Week:** fo-1.0-w2 · **Estimate:** 4h

### D16 · [MIFOSAC-872] Loan account and servicing
- **Screens:** Loan account (summary) · Repayment schedule · Transactions · Charges · Servicing actions sheet.
- **Content:**
  - Status, outstanding, overdue days and amount, next due, progress.
  - The schedule with paid, due and overdue rows.
  - Transactions with filters.
  - Servicing actions are permission-filtered: Repay, Re-age, Re-amortize, Interest pause, Recover from guarantor,
    Add charge.
- **Shown only with:** `READ_LOAN`; each servicing action needs its own code (`REAGE_LOAN`, `REAMORTIZE_LOAN`,
  `CREATE_INTEREST_PAUSE`, `RECOVERGUARANTEES_LOAN`…). Approval-type actions never show for the field officer.
- **Actions:** the permitted servicing actions · view schedule · share statement.
- **States:** submitted / approved / active / overdue / closed, each with who acts next · offline.
- **Build:** MIFOSAC-835 · **Redesign:** MIFOSAC-818 · **Week:** fo-1.0-w2 · **Estimate:** 3h

### D17 · [MIFOSAC-873] Savings: open, deposit, account
- **Screens:** Open savings / recurring deposit · Savings account · Deposit · Receipt.
- **Content:**
  - Product, the opening amount, mandatory deposit for recurring deposits.
  - Account: balance, available balance, transactions.
  - Deposit: amount, payment type, receipt.
- **Shown only with:** `CREATE_SAVINGSACCOUNT` / `CREATE_RECURRINGDEPOSITACCOUNT`, `READ_SAVINGSACCOUNT`,
  `DEPOSIT_SAVINGSACCOUNT`. Withdrawals are not in Release 1.
- **Actions:** open · deposit · share receipt.
- **States:** pending approval · active · offline (deposit queued).
- **Build:** MIFOSAC-836 · **Redesign:** MIFOSAC-819 · **Week:** fo-1.0-w2 · **Estimate:** 3h

### D18 · [MIFOSAC-874] Notes and documents with camera
- **Screens:** Notes list · Add note · Documents list · Capture document (camera, crop, name) · Viewer.
- **Content:**
  - Notes show author, date and text, on clients, groups, loans and savings.
  - Documents show type, name, date, size and a thumbnail.
- **Shown only with:** the note and document codes for each entity (`READ_CLIENTNOTE`, `CREATE_CLIENTNOTE`,
  `READ_GROUPNOTE`, `CREATE_LOANNOTE`, `CREATE_SAVINGSTRANSACTIONNOTE`, `READ_DOCUMENT`, `CREATE_DOCUMENT`).
- **Actions:** add · capture · upload · view · edit own note (`UPDATE_*NOTE`).
- **States:** upload queued offline · upload failed · large file warning.
- **Build:** MIFOSAC-838 · **Redesign:** MIFOSAC-822 · **Week:** fo-1.0-w3 · **Estimate:** 2h

### D19 · [MIFOSAC-875] Inbox: waiting for approval
- **Screens:** Inbox, with tabs *Submitted by me* (field officer) and *Needs my action* (approvers only) · Item detail
  with a status timeline.
- **Content:**
  - Each item: what it is, for whom, amount, submitted date, current status, who acts next and since when.
  - The timeline shows submitted → reviewed → approved → disbursed.
- **Shown only with:**
  - *Submitted by me* needs any create permission.
  - *Needs my action* needs any `APPROVE_*` / `ACTIVATE_*` / `*_CHECKER`; it isn't shown to the field officer.
- **Actions:** open the item · withdraw my submission (when permitted) · remind (later).
- **States:** nothing waiting · rejected (shows the reason and what to fix) · offline.
- **Build:** MIFOSAC-840 · **Redesign:** MIFOSAC-822 · **Week:** fo-1.0-w3 · **Estimate:** 2h

### D20 · [MIFOSAC-876] Reports
- **Screens:** Reports list · Run report (parameters) · Result (table, with chart where useful) · Saved results.
- **Content:**
  - Only the reports the user may run, grouped by type.
  - Each is marked "works offline" (last result saved) or "needs network".
  - Pinned reports appear first.
- **Shown only with:** each report's `READ_<report>` code. A report the user can't run is not listed.
- **Actions:** run · pin · share or export · open a saved result.
- **States:** offline with a saved result (shows its time) · offline without one · running · no data.
- **Build:** MIFOSAC-839 · **Redesign:** MIFOSAC-823 · **Week:** fo-1.0-w3 · **Estimate:** 2h

## Build impact of the app lock

App lock was planned for January (version 1.1). Shipping it in 1.0 brings three build tickets back into December,
week 3, next to the passcode hashing (MIFOSAC-718) already there:

| Ticket | Work | Hours |
|---|---|---:|
| MIFOSAC-433 | Passcode library moved to Compose Multiplatform (Android, iOS, desktop, web) | 8 |
| MIFOSAC-728 | Biometric unlock per platform | 8 |
| MIFOSAC-730 | Auto-lock on background (5 s) and inactivity, with re-auth | 6 |
| | **Added to December** | **22** |

December total: 335 + 16 (design) + 22 (app lock) = **373 hours**.

## Keeping it current

- When a review changes content, update this file first, then the ticket.
- When two tickets merge, record the merge here and close the other ticket as a duplicate.
- Each approved design is linked from its ticket, with the Stitch screen names.
