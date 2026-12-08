# Field Operations product documentation and training

**Date:** 2026-12-08 · **Status:** page tree built 8 Dec (57 pages incl. 8 end-to-end journeys and today's-app screens for 8 features,
[Mifos Field Operations · Documentation](https://therajanmaurya.atlassian.net/wiki/spaces/MW/pages/819238)); epic
[MIFOSAC-878](https://mifosforge.jira.com/browse/MIFOSAC-878) · **Rebuild:** `python3 plan-layer/docs/build-confluence.py <framework-root> pages.json`,
then publish (see the script header) · **Covers:** Release 1 (field officer) first, then each
later role as it ships · **Shared with:** the Mifos community, through the public repository

## Goal

Anyone who touches the field app can learn it and fix their own problems without asking a developer:

- a field officer using it in a village with no signal,
- the person who trains a branch of officers,
- the institution's administrator who sets up the server, roles and devices,
- a partner who rebrands it,
- a community developer who changes it.

The guide is written for people who aren't technical, and the technical parts are kept apart.

## Who reads it

| Reader | What they need | Technical? | First release |
|---|---|---|---|
| **Field officer** | Do today's work: meetings, collections, new clients, loan applications, offline and sync | No | R1 (Dec) |
| **Supervisor / branch manager** | Approvals, team progress, what is waiting on whom | No | R2 (Jan) |
| **Cashier, loan reviewer, other roles** | Their own tasks as each role is released | No | R3–R5 (Feb–Apr) |
| **Trainer** | Run a session: plan, practice tasks on the demo server, a check that people learned | No | R1 |
| **Institution administrator / IT** | Connect the app to their Mifos X server, set up roles and users, device and security policy, fix sync and access problems | Yes | R1 |
| **Partner / implementer** | Rebrand and ship their own version with "Powered by Mifos" | Yes | 1.2 (Feb) |
| **Contributor** | Architecture, modules, how to add a feature (exists today in `docs/architecture/`) | Yes | exists |

## The guides

The set follows four kinds of page, so each page does one job: learn, do, look up, understand.

| # | Guide | Kind | Reader | What is in it |
|---|---|---|---|---|
| G1 | **Getting started** | Learn | Everyone | Install, first launch (D1), choose a server or try a demo (D2a), sign in, set the app lock, the first download for offline |
| G2 | **Field officer guide** | Do | Field officer | One page per task: plan my day, find a client, register a client, record a collection at a centre meeting, take a repayment, start a loan application, open savings, add a note or document, work offline and sync |
| G3 | **"I can't see…" — access and permissions** | Look up | Everyone + admin | Why a button or screen is missing, and what to ask your administrator for (below) |
| G4 | **Offline and sync** | Understand | Everyone | What works offline, what a pending change means, conflicts ("changed on the server"), how to keep data safe |
| G5 | **Trainer kit** | Learn | Trainer | Half-day session plan, practice tasks on the demo server using *Try as field officer*, a short check, a printable sign-off sheet |
| G6 | **Quick reference cards** | Look up | Each role | One printable page per role: the five daily tasks and what each icon means |
| G7 | **Administrator guide** | Do + look up | Admin / IT | Server and tenant setup, importing the field-officer role (MIFOSAC-829 grant file), creating users, demo instances, app lock and auto-lock policy, device setup, security, logs and support |
| G8 | **Troubleshooting and FAQ** | Look up | Everyone | Messages the app shows, with what they mean and what to do; sign-in, sync, camera, location |
| G9 | **Glossary** | Look up | Everyone | Mifos X words in plain language: centre, group, JLG, collection sheet, disbursement, tranche, maker-checker |
| G10 | **Release notes** | Look up | Everyone | What changed for users in each version, with screenshots |
| G11 | **Partner guide** | Do | Partner | Rebrand, white-label settings, the Powered by Mifos mark (MIFOSAC-810) |
| G12 | **Developer docs** | Understand | Contributor | Today's `docs/architecture/`, plus one page per feature module |

## Missing permissions (G3)

The app hides what a user can't do; it never shows a disabled button (MIFOSAC-792). That keeps screens clean, but
it means a user with a missing permission sees *nothing* and doesn't know why. The guide closes that gap.

- **"Who can do this" box on every task page:** the action in plain words, the Mifos X permission code, and the
  role that normally holds it. For example: *Record a loan repayment* · `REPAYMENT_LOAN` · field officer (added
  in Release 1).
- **"I can't see…" page:** a symptom table, written the way users say it, such as "There is no Collect tab",
  "I can't approve a loan" or "Reports is empty". For each one: the likely missing permission, whether it is
  expected for that role (field officers don't approve loans, by design), and the exact message to send the
  administrator.
- **Permission reference (admin):** every field-app action grouped by area, with its plain label, code and
  release. It is **generated** from the app's own catalogue (`core/model/permission-catalogue/labels.tsv` and
  `scope.tsv`) and the release map, so it can never drift from what the app enforces.
- **Role recipes (admin):** the field-officer grant (93 codes + 20 for collections) and later roles, ready to
  import, with a check that a user has everything their role needs.
- **In the app (product proposal, not in this plan):** a "Why can't I…?" link in Help that opens G3, and the
  *All features* screen (by role, already built) linked from the guide as the way to check what you have.

## Screenshots

- **Taken by the app itself, not by hand.** The Maestro flows that already test each feature on a device get a
  screenshot step, run on the **demo server with the demo field-officer user**. A release re-runs them, so the
  pictures always match the shipped app.
- **Sizes:** phone for field tasks, plus tablet, desktop and web where the page is about those.
- **Only demo data.** No real client, loan or name ever appears in a screenshot.
- **Callouts** (numbered circles matching the steps) are added in the page, not burned into the image, so
  translating the page doesn't mean redrawing the image.
- Design-time pictures (the approved Stitch screens) are used only until the built screen exists.

## Where it lives and how it is shared

- **One source:** Markdown in the public repository, `docs/guide/` next to the existing `docs/architecture/`. The
  Docsify site already there renders it with no build step. It is published to GitHub Pages and versioned with
  each release, so the guide for 1.0 stays available when 1.1 ships.
- **Community:** anyone can fix or translate a page with a pull request. It is reviewed like code, and the
  existing docs check runs on it.
- **Print:** G5 and G6 are also produced as PDFs for training rooms with no internet.
- **Inside the app:** Help opens the matching page.
- **Confluence:** keeps only this plan and its status, not the guide itself, so there is one copy.

## Languages

English first. Then the languages of the institutions running pilots. The reference roles on mifos-bank-2 are
Spanish, so **Spanish is second**, then French, Hindi and Swahili as the community asks. The app already has 19
languages. Page structure and screenshot names are language-neutral, and screenshots are retaken per language
from the same flows.

## Writing rules

- Plain words, short sentences, one task per page. Field pages aim at a reader of about 12 years old in their
  own language.
- Numbered steps, each with what you tap and what you should see next.
- Every task page has the same five parts: **Before you start** (what you need, who can do this) · **Steps** ·
  **If you are offline** · **If something goes wrong** · **Related**.
- The app's own words, exactly as on screen.
- Technical detail (codes, endpoints, configuration) sits in a collapsed "For administrators" box, so field
  readers never have to read it.

## Example page (from D1, already built)

> **Start the app for the first time**
>
> **Before you start:** the app installed on your phone. Anyone can do this.
>
> 1. Open the app. You see *Work anywhere, even offline*. Tap **Next** through the four pages, or **Skip**.
> 2. On *Before you start*, tap **Allow** for location, camera and notifications. You can tap **Not now** and
>    allow them later.
> 3. On *Your privacy*, choose whether to share usage analytics and crash reports. Both are off unless you turn
>    them on. Nothing about your clients, loans or savings is ever sent.
> 4. Tap **Continue without sharing** (or **Allow and get started**). The sign-in screen opens.
>
> **If you are offline:** all of this works without signal.
> **If something goes wrong:** you said Not now to the camera and now need it → Settings › Permissions.
> **For administrators:** the onboarding shows once per device; branding comes from the server.

## How it stays current

- **A feature is not done until its pages are.** Each D-ticket and its build story add their G2/G3 pages and
  flow screenshots in the same pull request. Review checks the page against the app.
- The release checklist re-runs the screenshot flows and writes the release notes (G10).
- The docs check is extended to the guide: broken links, missing screenshots, and a task page missing one of
  the five parts fail the check.

## Plan and effort

| When | Work | Hours |
|---|---|---:|
| Week 1–2 (Dec) | Guide structure, page template, writing rules; screenshot step in the Maestro flows; G1 from D1/D2/D2a | 10 |
| Week 1–4 (Dec) | G2 field officer pages as each feature ships (about 45 min each × 14 tasks) | 11 |
| Week 2 (Dec) | G3 generator for the permission reference + "I can't see…" page + field-officer role recipe | 6 |
| Week 3 (Dec) | G7 administrator guide (setup, roles, devices, security) and G4 offline and sync | 8 |
| Week 4 (Dec) | G5 trainer kit, G6 quick card for the field officer, G8/G9, G10 for 1.0; publish to GitHub Pages | 10 |
| **December** | **Release 1 documentation** | **45** |
| Jan–Apr 2027 | Supervisor, cashier, servicing and shares pages as each role ships (about 8 h per release); Spanish translation (about 12 h) | 44 |
| Feb 2027 | G11 partner guide with the rebrand work | 4 |

The 45 December hours are on top of the 353 planned. Two ways to fit them: contributors write the G2 pages for the
features they build (the build stories already include a done-with-docs step), and the lead writes G1, G3 and G7.
Or the trainer kit and quick cards move to the first week of January, before the first pilot.

## Tickets (created 8 Dec)

Epic [MIFOSAC-878](https://mifosforge.jira.com/browse/MIFOSAC-878) "Field Operations documentation and training",
related to MIFOSAC-824 and MIFOSAC-830. Each story names its Confluence pages and has an *Estimate* line.

| Story | Work | Hours | Version | Week |
|---|---|---:|---|---|
| MIFOSAC-879 | Page tree, template, writing rules and status labels ✅ done 8 Dec | 4 | 1.0 | w1 |
| MIFOSAC-880 | Getting started | 4 | 1.0 | w2 |
| MIFOSAC-881 | Field officer guide, one page per task | 11 | 1.0 | w1–w4 |
| MIFOSAC-882 | Screenshots taken by the device test flows | 4 | 1.0 | w2 |
| MIFOSAC-883 | Access and permissions | 6 | 1.0 | w2 |
| MIFOSAC-884 | Administrator guide | 6 | 1.0 | w3 |
| MIFOSAC-885 | Troubleshooting, FAQ, offline and sync | 3 | 1.0 | w3 |
| MIFOSAC-886 | Trainer kit and quick reference cards | 6 | 1.0 | w4 |
| MIFOSAC-887 | Glossary and 1.0 release notes | 2 | 1.0 | w4 |
| MIFOSAC-888 | Publish to the repository and GitHub Pages | 4 | 1.0 | w4 |
| MIFOSAC-889 | In-app Help and "Why can't I…?" link | 3 | 1.1 | |
| MIFOSAC-890 | Spanish translation | 12 | 1.1 | |
| MIFOSAC-891 | Supervisor guide (Release 2) | 8 | 1.1 | |
| MIFOSAC-892 | Partner guide | 4 | 1.2 | |

1.0 documentation is 50 hours, so December is 425 hours: 335 base, 18 design detail, 22 app lock, 50 documentation.

## Decisions needed

1. Docs in the public repository and GitHub Pages, with Confluence keeping only the plan. Agreed?
2. Spanish as the second language. Or is there another pilot language?
3. Who writes the field officer pages: the contributor who builds each feature, or the lead?
4. The in-app "Why can't I…?" link: add it to Release 1 (about 3h), or leave it for 1.1?
