"""Builds the Mifos Field Operations documentation tree as Confluence storage pages (pages.json).

Content comes from the Release 1 design plan (D1-D20, D2a), the release stories (MIFOSAC-829..856) and the
app's permission catalogue. Steps for features not built yet follow the approved design and say so.

Run:     python3 build-confluence.py <framework-root> pages.json
Publish: for each page in order (parents first), POST /wiki/api/v2/pages or, when the title already exists in space
         MW (id 294914), PUT it with version+1 — via core/scripts/jira-api.sh --ws mifos-x --site therajanmaurya.atlassian.net.
         The root page parent is the space home (295026). When a feature ships, change its status to BUILT here and
         rebuild, so the page and its label stay in step with the app. publish-confluence.py does both and then
         checks every page renders with all its images:
           JIRA_API_CRED_FILE=$(core/scripts/secrets-get.sh mifos-x-jira-api-token --secure-temp) \
             python3 publish-confluence.py <dir holding pages.json>
Images:  d1-* (approved D1 screens) are attached to the plan page; cur-* (today's app, from idea-layer/mockups) to the
         documentation home page.
"""
import csv, html, json, sys

ROOT = sys.argv[1]  # framework root
WS = f"{ROOT}/workspaces/mifos-x/mifos-x-field-officer-app"
MAP = f"{WS}/plan-layer/plans/permission-release-map.tsv"
LABELS = f"{WS}/source/mifos-x-field-officer-app/core/model/permission-catalogue/labels.tsv"
PLAN_PAGE = "Field Operations 1.0 · Product plan (field officer Dec 2026, whole app Apr 2027)"
JIRA = "https://mifosforge.jira.com/browse/"
STITCH = "https://stitch.google.com/projects/7827654798820675169"
REPO = "https://github.com/openMF/mifos-x-field-officer-app"

# ── permission labels ────────────────────────────────────────────────────────────────────────────────────────
feat_label, act_label = {}, {}
for line in open(LABELS):
    if line.startswith("#") or not line.strip():
        continue
    p = line.rstrip("\n").split("\t")
    if p[0] == "feature":
        feat_label[p[1]] = p[2]
    elif p[0] == "action":
        act_label[p[1]] = p[2]

rows = list(csv.DictReader(open(MAP), delimiter="\t"))
by_code = {r["code"]: r for r in rows}

def plain(code):
    r = by_code.get(code)
    if not r:
        return code
    f = feat_label.get(r["feature"], r["feature"].title())
    a = act_label.get(r["action"], r["action"].title())
    return f"{a} · {f}" if r["action"] != "READ" else f"See {f.lower()}"

def holder(code):
    r = by_code.get(code)
    if not r:
        return "Depends on the role"
    if r["field_officer_role"] == "held":
        return "Field officer"
    if r["field_officer_role"] == "add":
        return "Field officer (added in Release 1)"
    return {"R2": "Supervisor", "R3": "Cashier / treasurer", "R4": "Loan reviewer",
            "R5": "Shares and surveys roles", "reports": "Each report's own permission"}.get(r["release"], r["release"])

# ── storage helpers ──────────────────────────────────────────────────────────────────────────────────────────
e = html.escape
def j(k): return f'<a href="{JIRA}{k}">{k}</a>'
def p(t): return f"<p>{t}</p>"
def h(n, t): return f"<h{n}>{t}</h{n}>"
def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def ol(items): return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
def table(head, body):
    th = "".join(f"<th>{c}</th>" for c in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body)
    return f"<table><tbody><tr>{th}</tr>{tr}</tbody></table>"
def macro(name, body, title=None, params=None):
    ps = "".join(f'<ac:parameter ac:name="{k}">{v}</ac:parameter>' for k, v in (params or {}).items())
    if title:
        ps = f'<ac:parameter ac:name="title">{title}</ac:parameter>' + ps
    return f'<ac:structured-macro ac:name="{name}">{ps}<ac:rich-text-body>{body}</ac:rich-text-body></ac:structured-macro>'
def info(b, t=None): return macro("info", b, t)
def tip(b, t=None): return macro("tip", b, t)
def note(b, t=None): return macro("note", b, t)
def warn(b, t=None): return macro("warning", b, t)
def expand(t, b): return macro("expand", b, t)
def lozenge(text, colour):
    return (f'<ac:structured-macro ac:name="status"><ac:parameter ac:name="colour">{colour}</ac:parameter>'
            f'<ac:parameter ac:name="title">{text}</ac:parameter></ac:structured-macro>')
def children(): return '<ac:structured-macro ac:name="children"><ac:parameter ac:name="all">true</ac:parameter></ac:structured-macro>'
def toc(): return '<ac:structured-macro ac:name="toc"><ac:parameter ac:name="maxLevel">2</ac:parameter></ac:structured-macro>'
DOCS_HOME = "Mifos Field Operations · Documentation"
def img(name, w):
    # D1 screens (d1-*) are attached to the plan page; today's-app screens (cur-*) to the docs home page.
    host = DOCS_HOME if name.startswith("cur-") else PLAN_PAGE
    return (f'<ac:image ac:width="{w}"><ri:attachment ri:filename="{name}">'
            f'<ri:page ri:space-key="MW" ri:content-title="{e(host)}" /></ri:attachment></ac:image>')
def gallery(items, w):
    out = ""
    for i in range(0, len(items), 4):
        chunk = items[i:i + 4]
        out += table([e(c) for c, _ in chunk], [[img(n, w) for _, n in chunk]])
    return out

# Today's app screens, from the idea-layer mockups (idea-layer/mockups/<feature>/stitch/NN-<feature>-<state>/screen.png)
CUR = {
    "signin": ["empty", "biometric-ready", "submitting", "validation-error", "transport-error", "offline", "locked-out", "success"],
    "home": ["loading", "content", "partial-failure", "error", "offline"],
    "clientList": ["loading", "content", "empty", "filtered-empty", "error", "offline", "searching", "filters-applied", "sort-filter-sheet"],
    "groupList": ["loading", "content", "empty", "filtered-empty", "error", "offline", "searching", "filters-applied", "sort-filter-sheet"],
    "centerList": ["loading", "content", "empty", "filtered-empty", "error", "offline", "searching", "filters-applied", "sort-filter-sheet"],
    "profile": ["loading", "content", "error", "offline", "change-password"],
    "documents": ["loading", "content", "empty", "error", "offline"],
    "offlineSync": ["loading", "content", "syncing", "partial-failure", "empty", "offline"],
}
STATE_CAPTION = {"empty": "Ready", "content": "In use", "biometric-ready": "Fingerprint offered", "submitting": "Signing in",
    "validation-error": "Field error", "transport-error": "Rejected", "offline": "Offline", "locked-out": "Locked out",
    "success": "Signed in", "loading": "Loading", "partial-failure": "Some parts failed", "error": "Couldn’t load",
    "filtered-empty": "No matches", "searching": "Searching", "filters-applied": "Filtered", "sort-filter-sheet": "Sort and filter",
    "change-password": "Change password", "syncing": "Syncing"}
def cur(feature, state):
    i = CUR[feature].index(state) + 1
    return f"cur-{feature}-{i:02d}-{state}.png"
def today(feature, title, redesign=None, w=170):
    items = [(STATE_CAPTION[s], cur(feature, s)) for s in CUR[feature]]
    lead = (f"How <strong>{title}</strong> looks in today’s app, in every state. "
            + (f"The Release 1 redesign ({j(redesign)}) replaces these screens; this section is updated when it ships."
               if redesign else ""))
    return h(2, "Screens in today’s app") + note(p(lead)) + gallery(items, w)
def link(title, text=None):
    return f'<ac:link><ri:page ri:content-title="{e(title)}" /><ac:plain-text-link-body><![CDATA[{text or title}]]></ac:plain-text-link-body></ac:link>'

BUILT, DESIGNED, PLANNED = ("BUILT", "Green"), ("DESIGN APPROVED", "Blue"), ("PLANNED", "Grey")
TODAY = ("IN TODAY’S APP", "Yellow")
LEGEND = table(["Label", "Means"], [
    [lozenge(*BUILT), "In the app now, in the new Release 1 design. Steps and screenshots match the shipped screens."],
    [lozenge(*TODAY), "Works in today’s app. Screenshots show today’s design; the Release 1 redesign updates them."],
    [lozenge(*DESIGNED), "Designed and approved; being built. Screenshots are the approved design."],
    [lozenge(*PLANNED), "Specified in its design ticket. Steps follow the specification and are checked when it ships."],
])

def banner(status, design=None, build=None, week=None):
    bits = [lozenge(*status)]
    if design: bits.append(f"Design {j(design)}")
    if build: bits.append("Build " + ", ".join(j(b) for b in build))
    if week: bits.append(f"Release 1, {week}")
    body = " · ".join(bits)
    if status == PLANNED:
        body += "<br />The steps below follow the approved specification. They are checked against the app, and screenshots are added, when the build story ships."
    return info(p(body))

def who(codes, extra=None):
    if not codes:
        return p("Everyone who can sign in. What you see inside still follows your role; see " +
                 link("I can’t see a button or screen") + ".")
    body =[[e(plain(c)), f"<code>{c}</code>", e(holder(c))] for c in codes]
    out = table(["To do this", "Permission", "Normally held by"], body)
    out += p(f"Missing something? See {link('I can’t see a button or screen')}." + (f" {extra}" if extra else ""))
    return out

pages = []
def page(key, parent, title, body):
    pages.append({"key": key, "parent": parent, "title": title, "body": body})

def feature(key, parent, title, status, oneline, codes, before, steps, offline, problems, admin, related,
            design=None, build=None, week=None, extra_top="", extra_after_steps="", screens=""):
    b = banner(status, design, build, week) + p(f"<strong>{oneline}</strong>") + extra_top
    b += h(2, "Who can do this") + who(codes)
    b += h(2, "Before you start") + ul(before)
    b += h(2, "Steps") + ol(steps) + extra_after_steps + screens
    b += h(2, "If you are offline") + p(offline)
    b += h(2, "If something goes wrong") + table(["You see", "What to do"], problems)
    b += expand("For administrators", admin)
    b += h(2, "Related") + ul(related)
    page(key, parent, title, b)

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# HOME
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
page("home", None, "Mifos Field Operations · Documentation",
    info(p("The field app for Mifos X: clients, collections, loans and savings, out in the field, with or without signal. "
           "This is the complete guide, for the people who use it, train others on it, set it up, and build it.")) +
    h(2, "Find your guide") +
    table(["I am…", "Start here", "Then"], [
        ["A <strong>field officer</strong>", link("Start here"), link("Field officer guide")],
        ["A <strong>supervisor or branch manager</strong>", link("Start here"), link("Other roles and what is coming")],
        ["A <strong>trainer</strong>", link("Trainer kit"), link("Quick reference cards")],
        ["An <strong>administrator or IT</strong> at an institution", link("Administrator guide"), link("Access and permissions")],
        ["Trying Mifos for the first time", link("Try it on a demo server"), link("What the app does")],
        ["A <strong>partner</strong> shipping their own version", link("Partner guide"), link("Administrator guide")],
        ["A <strong>developer</strong> or contributor", link("Developer guide"), link("Release notes")],
        ["Anyone who wants to see a whole piece of work, start to finish", link("End-to-end journeys"), link("Journey: a day in the field")],
    ]) +
    h(2, "From first look to everyday use") +
    table(["Stage", "Who", "Pages"], [
        ["1. Try it", "Anyone", f"{link('What the app does')} · {link('Try it on a demo server')}"],
        ["2. Set it up", "Administrator", f"{link('Connect your Mifos X server')} · {link('Roles and users')} · {link('Devices, app lock and security')}"],
        ["3. Train", "Trainer", f"{link('Trainer kit')} · {link('Quick reference cards')}"],
        ["4. Start", "Each user", f"{link('Start the app for the first time')} · {link('Sign in')} · {link('Lock the app')}"],
        ["5. Work every day", "Field officer", f"{link('Your day on Home')} · {link('Collect')} · {link('Work offline and sync')}"],
        ["6. Get help", "Everyone", f"{link('Troubleshooting and FAQ')} · {link('I can’t see a button or screen')}"],
        ["7. Grow", "Institution", f"{link('Other roles and what is coming')} · {link('Release notes')}"],
    ]) +
    h(2, "What each label means") + LEGEND +
    note(p("Release 1 (the field officer) ships by 31 December 2026, one feature at a time. Pages move from "
           "Planned to Built as each feature ships; each page names its design and build tickets. The documentation "
           "work itself is tracked in " + j("MIFOSAC-878") + ".")) +
    h(2, "All pages") + children())

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# 1. START HERE
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
page("start", "home", "Start here",
    p("Everything you need before your first working day, in order.") +
    ol([link("What the app does"), link("Try it on a demo server"), link("Start the app for the first time"),
        link("Sign in"), link("Choose or add a server"), link("Lock the app"), link("Download for offline work")]) +
    children())

page("what", "start", "What the app does",
    p("Mifos Field Operations is the mobile and desktop app for the staff of an institution that runs Mifos X. "
      "Field officers use it in villages and at centre meetings; branch staff use it at a desk.") +
    h(2, "Five sections") +
    table(["Section", "What you do there"], [
        ["<strong>Home</strong>", "Your day: the next meeting, what needs attention, what is waiting for approval."],
        ["<strong>Clients</strong>", "Find, register and update clients, groups and centres."],
        ["<strong>Collect</strong>", "Today’s meetings in route order, the collection sheet, repayments and deposits."],
        ["<strong>Inbox</strong>", "What you submitted and who acts on it next."],
        ["<strong>Reports</strong>", "The reports you may run, including saved results you can open offline."],
    ]) +
    h(2, "Three ideas behind it") +
    ul(["<strong>Works without signal.</strong> You download your clients and today’s meetings. Everything you record "
        "is saved on the phone and sent when you are back online.",
        "<strong>You only see what you may do.</strong> The app reads your role from Mifos X. A button you are not "
        "allowed to use is not shown at all, so screens stay simple. If something you expect is missing, see "
        + link("I can’t see a button or screen") + ".",
        "<strong>Someone else approves.</strong> A field officer creates and records; a supervisor approves and a "
        "cashier disburses. Every record shows its state and who acts next."]) +
    h(2, "Roles") +
    table(["Role", "Release", "Main work"], [
        ["Field officer", "1.0 (December 2026)", "Clients, collections, loan and savings applications, notes, reports"],
        ["Supervisor / branch manager", "1.1 (January 2027)", "Approvals, activation, team progress"],
        ["Cashier / treasurer", "1.2 (February 2027)", "Disbursal, deposits and withdrawals, charges, transfers"],
        ["Loan reviewer", "1.3 (March 2027)", "Rescheduling, closing, write-off, corrections"],
        ["Shares, working capital, surveys", "1.4 (April 2027)", "Share accounts, working-capital loans, field surveys"],
    ]) +
    p("Works on Android and iOS phones and tablets, on desktop (macOS, Windows, Linux) and in a web browser."))

page("demo", "start", "Try it on a demo server",
    banner(PLANNED, "MIFOSAC-877", ["MIFOSAC-831"], "week 1") +
    p("<strong>See the whole app with sample data before your institution connects its own server.</strong>") +
    p("The app lists published demo instances. Each shows the roles you can try. Pick one and the app fills in "
      "that role’s demo sign-in.") +
    ol(["Open the app. On the sign-in screen, tap <strong>Server</strong>.",
        "Under <strong>Demo instances</strong>, pick one. It shows a <em>Demo</em> badge and the roles you can try.",
        "Tap <strong>Try as field officer</strong> (or another role). The sign-in is filled in for you.",
        "Tap <strong>Sign in</strong>. You now see the app exactly as that role would."]) +
    warn(p("Demo servers are shared with everyone. Never enter real client information on a demo server.")) +
    tip(p("Trainers: every practice task in the " + link("Trainer kit") + " runs on a demo server, so a class can "
          "practise without touching real data.")))

D1_PHONE = [("1 Offline", "d1-01-intro-offline-phone.png"), ("2 Day planned", "d1-02-intro-planned-phone.png"),
            ("3 Capture", "d1-03-intro-capture-phone.png"), ("4 Role", "d1-04-intro-role-phone.png")]
D1_PHONE2 = [("5 Before you start", "d1-05-permissions-phone.png"), ("6 Your privacy", "d1-12-privacy-phone.png"),
             ("A switch on", "d1-12-privacy--choice-on-phone.png"), ("Save failed", "d1-12-privacy--save-failed-phone.png")]
feature("first", "start", "Start the app for the first time", BUILT,
    "The first time you open the app it shows what it does, asks for the phone permissions it needs, and asks what "
    "you are happy to share. It takes under a minute and happens once on each device.",
    [], ["The app installed on your phone, tablet or computer.", "Anyone can do this; you don’t need to be signed in."],
    ["Open the app. You see <em>Work anywhere, even offline</em>. Read the four short pages and tap <strong>Next</strong>, "
     "or tap <strong>Skip</strong>.",
     "On <em>Before you start</em>, the app asks for <strong>location</strong> (your route and distance), "
     "<strong>camera</strong> (photos and documents) and <strong>notifications</strong> (approvals and sync), one at a time. "
     "Tap <strong>Allow</strong>, or <strong>Not now</strong>. Not now never stops you.",
     "On <em>Your privacy</em>, choose whether to share usage analytics and crash reports. Both are off unless you turn "
     "them on. Nothing about your clients, loans or savings is ever sent.",
     "Tap <strong>Continue without sharing</strong>, or <strong>Allow and get started</strong> to turn both on. "
     "The sign-in screen opens."],
    "All of this works without signal.",
    [["You tapped Not now and later need the camera or location", "The app tells you how to turn it on in your phone’s Settings. Everything else keeps working; for example the route list works without the map distance."],
     ["<em>Couldn’t save your choices</em> on the privacy page", "Tap the button again. Nothing is shared until your choice is saved."],
     ["You want to change your privacy choice", "Settings › Privacy."]],
    ul(["Shown once per device, before sign-in. The institution’s logo, name and colours replace the defaults when the server provides them.",
        "Desktop shows notifications only; web asks for nothing at first and offers notifications later in Settings.",
        f"Design {j('MIFOSAC-857')} · built in {f'<a href=\"{REPO}/pull/2715\">#2715</a>'} · 19 languages."]),
    [link("Sign in"), link("Lock the app")], design="MIFOSAC-857", build=["MIFOSAC-831"], week="week 1",
    extra_after_steps=h(3, "Phone") + gallery(D1_PHONE, 160) + gallery(D1_PHONE2, 160) +
        h(3, "Tablet") + gallery([
            ("1 Offline", "d1-01-intro-offline-wide.png"), ("2 Day planned", "d1-02-intro-planned-wide.png"),
            ("3 Capture", "d1-03-intro-capture-wide.png"), ("4 Role", "d1-04-intro-role-wide.png"),
            ("5 Before you start", "d1-05-permissions-wide.png"), ("6 Your privacy", "d1-12-privacy-wide.png"),
            ("A switch on", "d1-12-privacy--choice-on-wide.png"), ("Save failed", "d1-12-privacy--save-failed-wide.png")], 240) +
        h(3, "Desktop") + gallery([
            ("1 Your branch at a glance", "d1-06-desk-glance-desktop.png"), ("2 Review and approve", "d1-07-desk-approve-desktop.png"),
            ("3 Works offline", "d1-08-desk-offline-desktop.png"), ("3 Notifications allowed", "d1-08-desk-offline--notifications-granted-desktop.png"),
            ("3 Notifications declined", "d1-08-desk-offline--notifications-denied-desktop.png"), ("Your privacy", "d1-12-privacy--desktop-desktop.png")], 240) +
        h(3, "Web") + gallery([
            ("1 Any browser", "d1-09-web-browser-web.png"), ("2 Your role", "d1-10-web-role-web.png"),
            ("3 Use the mobile app", "d1-11-web-app-web.png"), ("Your privacy", "d1-12-privacy--web-web.png")], 240))

feature("signin", "start", "Sign in", PLANNED,
    "Sign in with the username and password your institution gave you. The first time, the app downloads what you "
    "need to work offline.",
    [], ["Your username and password from your administrator.", "Signal for your first sign-in on this device."],
    ["The sign-in screen shows your institution’s logo and name.",
     "Check the server shown under the form. To change it, tap <strong>Server</strong> (see " + link("Choose or add a server") + ").",
     "Enter your username and password and tap <strong>Sign in</strong>.",
     "The first time, the app offers to <strong>Get ready for offline</strong>: your offices, clients, today’s meetings, "
     "products and permissions, with the size. Tap <strong>Download now</strong>, or <strong>Later</strong>.",
     "Set your passcode next (see " + link("Lock the app") + ")."],
    "After your first online sign-in, you can sign in again offline with your passcode.",
    [["Wrong username or password", "Check the server first: a correct password on the wrong server fails too. Then retype."],
     ["Account locked", "Too many wrong attempts. Ask your administrator to unlock it."],
     ["No network on your first sign-in", "Move to where there is signal. The first sign-in on a device needs the server."],
     ["The download paused", "It resumes on its own when you are back online."]],
    p("Sign-in uses the Mifos X user account. The user needs a role with the permissions in " + link("Field officer role") + "."),
    [link("Choose or add a server"), link("Download for offline work"), link("Lock the app")],
    design="MIFOSAC-858", build=["MIFOSAC-831"], week="week 1", screens=today("signin", "sign-in", "MIFOSAC-858", 230))

feature("server", "start", "Choose or add a server", PLANNED,
    "Pick the Mifos X server you work on: a demo instance to try the app, or your institution’s own server.",
    [], ["Your institution’s server address and tenant ID, from your administrator (only for your own server)."],
    ["On the sign-in screen tap <strong>Server</strong>, or open <strong>Settings › Server</strong>.",
     "The list has two parts: <strong>Demo instances</strong> and <strong>Your servers</strong>. The one in use is marked <em>In use</em>.",
     "To add yours, tap <strong>Add server</strong> and enter a name, the server address and the tenant ID. Port and API path are under <em>Advanced</em> and rarely need changing.",
     "Tap <strong>Test connection</strong>. Save is available only when the app reaches a Mifos X server and finds the tenant.",
     "Tap <strong>Save</strong>, then <strong>Use this server</strong>."],
    "The demo list is kept on the device, so you can see it offline (with when it was last updated). Testing or switching needs signal.",
    [["Unreachable", "Check the address and your signal, or ask your administrator if the server is up."],
     ["Certificate problem", "The server’s security certificate isn’t trusted. Tell your administrator; don’t work around it."],
     ["Not a Mifos X server / tenant not found", "Check the address and tenant ID with your administrator."],
     ["Switching while signed in", "You will be signed out. Changes not yet synced block the switch until they sync, or you discard them on purpose."],
     ["A warning about <code>http</code>", "The address isn’t secure. Use the <code>https</code> address if your server has one."]],
    p("Passwords for your own servers are never saved. Your servers are stored on the device only. " + link("Connect your Mifos X server") + " explains the server side."),
    [link("Try it on a demo server"), link("Sign in"), link("Connect your Mifos X server")],
    design="MIFOSAC-877", build=["MIFOSAC-831"], week="week 1")

feature("lock", "start", "Lock the app", PLANNED,
    "A passcode, and fingerprint or face unlock, keep client data safe if the phone is lost or left on a table.",
    [], ["Signed in for the first time."],
    ["After your first sign-in, create a passcode and confirm it.",
     "If your device has fingerprint or face unlock, the app offers it. Turn it on, or keep the passcode only.",
     "From now on, the app locks when you leave it for more than 5 seconds, after a few minutes without use, and every time it starts.",
     "Unlock with your fingerprint or face, or tap <strong>Use passcode</strong>.",
     "Change the timer or the unlock method in <strong>Settings › Security</strong>."],
    "Unlocking works offline.",
    [["Wrong passcode", "The app shows how many attempts are left."],
     ["Five wrong attempts", "You are signed out and must sign in fully. Your downloaded data stays encrypted and your waiting changes are kept."],
     ["Fingerprint or face changed on the phone", "Enter your passcode once; the app offers biometric again."],
     ["Forgot passcode", "Tap <strong>Forgot passcode</strong> and sign in again with your password."]],
    ul(["The institution can set a stricter policy that users can’t loosen.",
        "App content is hidden in the app switcher; screenshots of sensitive screens are blocked on Android.",
        "<code>BYPASS_TWOFACTOR</code> does not bypass the app lock.",
        f"Build {j('MIFOSAC-728')} (biometric), {j('MIFOSAC-730')} (auto-lock), {j('MIFOSAC-433')} (passcode), {j('MIFOSAC-718')} (passcode hashing)."]),
    [link("Devices, app lock and security"), link("Sign in")], design="MIFOSAC-859", build=["MIFOSAC-728", "MIFOSAC-730", "MIFOSAC-433"], week="week 1",
    extra_top=table(["Device", "Unlock with"], [["Android", "Fingerprint or face"], ["iPhone / iPad", "Face ID or Touch ID"],
        ["Mac", "Touch ID"], ["Windows", "Windows Hello"], ["Web", "The device’s passkey where available, else the passcode"]]))

feature("download", "start", "Download for offline work", PLANNED,
    "Before you go where there is no signal, download the centres and days you will visit.",
    [], ["Signal (Wi-Fi is best for the first download).", "Your offices and centres; you can only download your own."],
    ["Tap the sync icon at the top of any screen. The <em>Sync &amp; offline</em> panel opens.",
     "Tap <strong>Download</strong>. Choose the centres and dates you will visit.",
     "Check the size, then start. The panel shows the last download time and size."],
    "Once downloaded, you can find clients, open profiles, run the collection sheet and record payments with no signal.",
    [["Low storage", "The panel shows storage used. Download fewer days, or free space on the phone."],
     ["Download failed", "Tap Retry when you have signal."]],
    p("Download choices are limited to the user’s offices and centres."),
    [link("Work offline and sync"), link("Collect")], design="MIFOSAC-862", build=["MIFOSAC-831"], week="week 1")

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# 2. FIELD OFFICER GUIDE
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
page("fo", "home", "Field officer guide",
    p("One page per task, in the order of a working day. Each page has the same parts: <em>Who can do this</em>, "
      "<em>Before you start</em>, <em>Steps</em>, <em>If you are offline</em> and <em>If something goes wrong</em>.") +
    table(["When", "Task"], [
        ["Morning", f"{link('Your day on Home')} · {link('Download for offline work')}"],
        ["At a centre meeting", f"{link('Collect')} · {link('Run a collection sheet')} · {link('Take a loan repayment')}"],
        ["With a client", f"{link('Find anything')} · {link('Client profile')} · {link('Register a client')} · {link('Apply for a loan')} · {link('Open savings and take a deposit')} · {link('Notes and documents')}"],
        ["Groups and centres", link("Groups and centres")],
        ["Any time", f"{link('Create something new')} · {link('Inbox: waiting for approval')} · {link('Reports')} · {link('Work offline and sync')} · {link('Your account and password')}"],
    ]) + p("To follow a whole piece of work across these pages, see " + link("End-to-end journeys") + ".") + LEGEND + children())

feature("homepage", "fo", "Your day on Home", PLANNED,
    "Home shows your day: where to go next, what needs your attention, and what is waiting on someone else.",
    ["READ_CALENDAR"], ["Signed in. Downloaded today’s meetings for offline days."],
    ["Open the app. <strong>Next stop</strong> shows your next meeting, with <strong>Start collection</strong> and <strong>Directions</strong>.",
     "<strong>Your actions</strong> lists what you may do (only actions you are allowed).",
     "<strong>Needs attention</strong> lists overdue clients and failed changes.",
     "<strong>Waiting for approval</strong> shows what you submitted and who acts next.",
     "<strong>Recent clients</strong> and <strong>Your reports</strong> take you back to what you used last.",
     "Tap your picture (top right) for profile, settings, offline &amp; sync, help and sign out."],
    "Home shows the downloaded day.",
    [["No meetings today", "Home says so; nothing is wrong."], ["Nothing needs attention", "A short positive line, not an empty box."],
     ["First sync still running", "Home fills in as the download finishes."]],
    p("Each Home module has its own permission gate; the navigation sections are derived from the user’s permissions. A read-only user sees Find a client and Reports."),
    [link("Collect"), link("Inbox: waiting for approval")], design="MIFOSAC-860", build=["MIFOSAC-831"], week="week 1",
    screens=today("home", "Home", "MIFOSAC-860"))

feature("search", "fo", "Find anything", PLANNED,
    "One search box finds clients, groups, centres, loans and savings.",
    ["READ_CLIENT", "READ_GROUP", "READ_CENTER", "READ_LOAN", "READ_SAVINGSACCOUNT"], ["Signed in."],
    ["Tap the search bar at the top.", "Before you type, it shows recent searches and records you opened.",
     "Type a name or account number. Results are grouped by type, with name, account number, office and status.",
     "Narrow with the type chips (only the types you may see are shown).", "Tap a result to open it."],
    "Search looks through what you downloaded, and says <em>offline results</em>.",
    [["No results", "Check the spelling or try the account number. Offline, the record may not be downloaded."]],
    p("One chip per readable type: each needs its READ code."),
    [link("Client profile"), link("Groups and centres")], design="MIFOSAC-861", build=["MIFOSAC-831"], week="week 1")

feature("create", "fo", "Create something new", PLANNED,
    "The Create button opens every action you may take, grouped so you find it quickly.",
    ["CREATE_CLIENT", "CREATE_LOAN", "CREATE_SAVINGSACCOUNT", "REPAYMENT_LOAN", "DEPOSIT_SAVINGSACCOUNT"], ["Signed in."],
    ["Tap <strong>Create</strong>. A full-screen sheet opens.",
     "Actions are grouped: Collect money · Clients · Loans · Savings · Records. Each has a one-line hint.",
     "Tap an action. If it needs a client, pick the client first.",
     "The footer tells you who handles approvals."],
    "The action is saved and sent later; the app tells you so.",
    [["An action you expect isn’t there", "Your role doesn’t include it. See " + link("I can’t see a button or screen") + "."]],
    p("Each action needs its own permission; groups with nothing permitted are removed."),
    [link("Register a client"), link("Apply for a loan")], design="MIFOSAC-863", build=["MIFOSAC-831"], week="week 1")

page("clients", "fo", "Clients", p("Find, open and register clients.") + children())

feature("dir", "clients", "Client directory", PLANNED,
    "Browse your clients, groups and centres, with filters.",
    ["READ_CLIENT", "READ_GROUP", "READ_CENTER", "CREATE_CLIENT"], ["Signed in."],
    ["Open <strong>Clients</strong>. Tabs switch between Clients, Groups and Centres (only the ones you may see).",
     "Each client shows photo or initials, name, account number, centre and group, status and the loan amount outstanding.",
     "Tap the filter to narrow by status (Active, Pending, Closed), office, centre, or <em>my clients</em>.",
     "Tap <strong>New</strong> to register a client."],
    "Only downloaded clients are listed, marked as such. New clients not yet sent show a clock.",
    [["No clients yet", "Check the filter, or download your centres."]],
    p("With only one readable type, the tabs are hidden. On tablets, the list and the open record sit side by side."),
    [link("Client profile"), link("Register a client")], design="MIFOSAC-864", build=["MIFOSAC-832", "MIFOSAC-833"], week="week 1",
    screens=today("clientList", "the client list", "MIFOSAC-864"))

feature("profile", "clients", "Client profile", PLANNED,
    "Everything about one client, and the actions you can take for them.",
    ["READ_CLIENT", "READ_CLIENTIDENTIFIER", "READ_ADDRESS", "READ_DATATABLE", "READ_CLIENTNOTE", "READ_DOCUMENT", "CLOSE_CLIENT", "REACTIVATE_CLIENT"],
    ["Open the client from search, the directory or a meeting."],
    ["The top shows photo, name, status, account number, centre and group, and their field officer.",
     "Quick actions: <strong>Repay</strong>, <strong>Deposit</strong>, <strong>New loan</strong>, <strong>Add note</strong>, <strong>Documents</strong> (only those you may use).",
     "<strong>Accounts</strong>: loans with outstanding amount, next due date and progress; savings with balance.",
     "<strong>Details</strong>: identifiers, address, family and extra fields.",
     "<strong>Notes and documents</strong>.",
     "Anything waiting for approval shows who acts next."],
    "You see the last downloaded copy, with its time.",
    [["Pending activation", "The profile says who activates (usually your supervisor)."], ["Closed", "Reactivate if you are allowed."]],
    p("Each tab needs its read code; each quick action its own code."),
    [link("Take a loan repayment"), link("Apply for a loan"), link("Notes and documents")], design="MIFOSAC-865", build=["MIFOSAC-832"], week="week 1")

feature("newclient", "clients", "Register a client", PLANNED,
    "Register a new client in short steps, with photo and ID taken on the spot.",
    ["CREATE_CLIENT", "UPDATE_CLIENT", "CREATE_CLIENTIDENTIFIER", "CREATE_CLIENTIMAGE", "CREATE_ADDRESS", "CREATE_FAMILYMEMBERS"],
    ["The client with you, and their ID document.", "Camera permission for the photo and ID."],
    ["Tap <strong>Create › New client</strong>, or <strong>New</strong> in the directory.",
     "<strong>Basic details</strong>. Office, staff, centre and group are filled in from where you started.",
     "<strong>KYC identifiers</strong>: take a photo of the ID.", "<strong>Address</strong>, then <strong>Family</strong>.",
     "<strong>Photo</strong> of the client.", "<strong>Review</strong> everything, then <strong>Submit</strong>.",
     "The client is now <em>waiting for activation</em> by your supervisor."],
    "The client is saved on the phone and sent when you are back online (“will sync”). You can also <strong>Save draft</strong> and finish later.",
    [["A field is marked red", "The message under it says what to fix."], ["The server refused it", "It is kept as a draft with the reason; fix and resend."]],
    p("Only the fields the tenant requires are shown, with optional ones collapsed. Each step appears only with its code."),
    [link("Client profile"), link("Inbox: waiting for approval")], design="MIFOSAC-866", build=["MIFOSAC-832"], week="week 1")

feature("groups", "fo", "Groups and centres", PLANNED,
    "See a centre’s meeting, its groups and what is due, and a group’s members and totals.",
    ["READ_CENTER", "READ_GROUP", "READ_GROUPNOTE", "CREATE_GROUPNOTE", "READ_CALENDAR"], ["Open a centre or group from Clients or search."],
    ["A <strong>centre</strong> shows its next meeting, meeting day and place on a map, its groups, the total due today and collection history.",
     "A <strong>group</strong> shows its members (with the leader), loan and savings totals and group notes.",
     "Tap <strong>Start collection</strong> to open the collection sheet, or <strong>Directions</strong> for the way there."],
    "You see the downloaded copy.",
    [["Pending group or centre", "Shows who activates it."], ["No meeting scheduled", "Ask your supervisor to set the meeting calendar."]],
    p("Creating and administering groups and centres is the supervisor’s work (Release 2, " + j("MIFOSAC-842") + ")."),
    [link("Run a collection sheet")], design="MIFOSAC-867", build=["MIFOSAC-833"], week="week 2",
    screens=today("groupList", "the group list", "MIFOSAC-864") + today("centerList", "the centre list", "MIFOSAC-864").replace(h(2, "Screens in today’s app"), "", 1))

page("collect", "fo", "Collect", p("Today’s meetings, collecting at a meeting, and single repayments.") + children())

feature("route", "collect", "Today’s route and map", PLANNED,
    "Your meetings for today in route order, as a list or on a map.",
    ["READ_COLLECTIONSHEET", "REPAYMENT_LOAN", "DEPOSIT_SAVINGSACCOUNT"], ["Today’s meetings downloaded."],
    ["Open <strong>Collect</strong>. Stops are in route order with time, distance, clients and amount.",
     "Each stop shows collected, partly, not yet or overdue. The top shows the route total and progress.",
     "Filter: All, Not yet, Overdue. Switch between list and map.",
     "Tap a stop for details: <strong>Start collection</strong>, <strong>Directions</strong>, <strong>Call group leader</strong>."],
    "The list always works offline. The map may have no background without signal.",
    [["No meetings today", "Nothing is scheduled for you today."], ["Route not set", "Stops are listed by time instead."]],
    p("The Collect section appears with any of the three codes."),
    [link("Run a collection sheet")], design="MIFOSAC-868", build=["MIFOSAC-837"], week="week 2")

feature("sheet", "collect", "Run a collection sheet", PLANNED,
    "Take attendance and record every payment at a centre meeting, even with no signal.",
    ["READ_COLLECTIONSHEET", "SAVE_COLLECTIONSHEET", "SAVECOLLECTIONSHEET_CENTER", "SAVECOLLECTIONSHEET_GROUP", "SAVEORUPDATEATTENDANCE_MEETING", "DEPOSIT_SAVINGSACCOUNT"],
    ["The meeting downloaded (it is, if you downloaded today)."],
    ["From the stop, tap <strong>Start collection</strong>.",
     "The top shows the centre, date, collected of expected, and present of total.",
     "For each member, mark <strong>present</strong> or <strong>absent</strong>.",
     "Check the loan and savings amounts. Change an amount if the member paid less or more; short payments are highlighted.",
     "If everyone paid in full, tap <strong>Mark all paid</strong>.",
     "Review the summary: totals by type and the cash you should have.",
     "Tap <strong>Submit</strong>. Print or share the receipt."],
    "This is the main offline task. The sheet is saved on the phone and sent when you are back online.",
    [["Sync failed", "Open " + link("Work offline and sync") + " and tap Retry."], ["Cash doesn’t match", "Recount, then check the highlighted short payments."]],
    p("Savings columns appear only with <code>DEPOSIT_SAVINGSACCOUNT</code>. Field officers get the collection codes added to their role in Release 1 (" + j("MIFOSAC-829") + ")."),
    [link("Today’s route and map"), link("Work offline and sync")], design="MIFOSAC-869", build=["MIFOSAC-837"], week="week 2")

feature("repay", "collect", "Take a loan repayment", PLANNED,
    "Record a single repayment and give the client a receipt.",
    ["REPAYMENT_LOAN"], ["Open the client, the loan, or the repayment from a meeting."],
    ["Tap <strong>Repay</strong>. The loan summary shows outstanding, overdue and the next instalment.",
     "Pick <strong>Due</strong>, <strong>Full</strong> or <strong>Other</strong> and check the amount.",
     "Check the payment type, date and add a note if needed.", "Confirm. Share the receipt; it shows the new outstanding amount."],
    "The receipt says <em>not synced yet</em> until you are back online.",
    [["Amount over outstanding", "Lower it to at most the outstanding amount."], ["Date refused", "Your institution limits back-dated payments; use today or ask your supervisor."]],
    p("Opens from the client profile, loan account, collection sheet and Your actions."),
    [link("Loan account"), link("Run a collection sheet")], design="MIFOSAC-870", build=["MIFOSAC-835"], week="week 2")

page("loans", "fo", "Loans", p("Apply for a loan and look after a running one.") + children())

feature("apply", "loans", "Apply for a loan", PLANNED,
    "Apply for a loan for a client, with the repayment schedule shown as you go.",
    ["CREATE_LOAN", "CREATE_COLLATERAL", "CREATE_GUARANTOR", "CREATE_LOANCHARGE", "CREATE_DOCUMENT"], ["The client’s profile open. Documents to photograph, if the product needs them."],
    ["Tap <strong>New loan</strong> and choose the product.",
     "<strong>Terms</strong>: amount, tenure and purpose. The product limits are shown beside each field and the schedule updates as you type.",
     "Add <strong>collateral</strong>, <strong>guarantors</strong>, <strong>charges</strong> and <strong>documents</strong> if needed.",
     "<strong>Review</strong>, then <strong>Submit</strong>.",
     "The app tells you who approves next (your supervisor) and when it can be paid out."],
    "Saved on the phone and sent later. You can <strong>Save draft</strong> at any step.",
    [["Outside product limits", "Change the amount or tenure to within the limits shown."], ["Rejected later", "Your Inbox shows the reason and what to fix."]],
    p("Group and JLG loans appear only with group permissions. Approval and disbursal are Release 2 and 3."),
    [link("Inbox: waiting for approval"), link("Loan account")], design="MIFOSAC-871", build=["MIFOSAC-834"], week="week 2")

feature("loanacc", "loans", "Loan account", PLANNED,
    "See a loan’s status, schedule and transactions, and take the servicing actions you are allowed.",
    ["READ_LOAN", "REAGE_LOAN", "REAMORTIZE_LOAN", "CREATE_INTEREST_PAUSE", "RECOVERGUARANTEES_LOAN"], ["Open the loan from the client profile."],
    ["The top shows status, outstanding, overdue days and amount, next due and progress.",
     "<strong>Schedule</strong>: paid, due and overdue rows.", "<strong>Transactions</strong>, with filters.",
     "Tap <strong>Actions</strong> for Repay, Re-age, Re-amortize, Interest pause, Recover from guarantor or Add charge (only those you may use).",
     "Share a statement."],
    "You see the downloaded copy.",
    [["An action you expect is missing", "Approval-type actions never show for field officers. See " + link("I can’t see a button or screen") + "."]],
    p("Each servicing action needs its own code."),
    [link("Take a loan repayment")], design="MIFOSAC-872", build=["MIFOSAC-835"], week="week 2")

feature("savings", "fo", "Open savings and take a deposit", PLANNED,
    "Open a savings or recurring deposit account and record deposits.",
    ["CREATE_SAVINGSACCOUNT", "CREATE_RECURRINGDEPOSITACCOUNT", "READ_SAVINGSACCOUNT", "DEPOSIT_SAVINGSACCOUNT"], ["The client’s profile open."],
    ["To open: choose the product and the opening amount (and the regular deposit for a recurring deposit). Submit; it waits for approval.",
     "To see an account: balance, available balance and transactions.",
     "To deposit: tap <strong>Deposit</strong>, enter the amount and payment type, confirm, and share the receipt."],
    "Deposits wait on the phone and are sent later.",
    [["Pending approval", "The account can’t take deposits until it is approved."]],
    p("Withdrawals are not in Release 1 (cashier, Release 3)."),
    [link("Run a collection sheet")], design="MIFOSAC-873", build=["MIFOSAC-836"], week="week 2")

feature("notes", "fo", "Notes and documents", PLANNED,
    "Add notes and photograph documents on clients, groups, loans and savings.",
    ["READ_CLIENTNOTE", "CREATE_CLIENTNOTE", "READ_GROUPNOTE", "CREATE_LOANNOTE", "CREATE_SAVINGSTRANSACTIONNOTE", "READ_DOCUMENT", "CREATE_DOCUMENT"],
    ["Camera permission for documents."],
    ["Open the client, group, loan or savings, then <strong>Notes</strong> or <strong>Documents</strong>.",
     "<strong>Add note</strong>: type and save. You can edit your own notes.",
     "<strong>Capture document</strong>: take the photo, crop, name it, save."],
    "Uploads wait on the phone and are sent later.",
    [["Upload failed", "Retry from " + link("Work offline and sync") + "."], ["Large file warning", "Retake at a lower size if you can."]],
    p("Each entity has its own note and document codes."),
    [link("Client profile")], design="MIFOSAC-874", build=["MIFOSAC-838"], week="week 3",
    screens=today("documents", "Documents", "MIFOSAC-874"))

feature("inbox", "fo", "Inbox: waiting for approval", PLANNED,
    "See everything you submitted, its status, and who acts next.",
    [], ["Signed in."],
    ["Open <strong>Inbox</strong>. <em>Submitted by me</em> lists your submissions.",
     "Each shows what it is, for whom, amount, date, status, who acts next and since when.",
     "Open one to see its timeline: submitted → reviewed → approved → disbursed.",
     "Withdraw a submission if you are allowed."],
    "You see the last synced status.",
    [["Rejected", "The item shows the reason and what to fix."], ["Nothing waiting", "All your submissions are done."]],
    p("<em>Needs my action</em> appears only for approvers (any APPROVE_, ACTIVATE_ or _CHECKER code); it isn’t shown to the field officer."),
    [link("Apply for a loan"), link("Register a client")], design="MIFOSAC-875", build=["MIFOSAC-840"], week="week 3")

feature("reports", "fo", "Reports", PLANNED,
    "Run the reports you are allowed to, and keep results to read offline.",
    [], ["Signal to run a report; none to open a saved result."],
    ["Open <strong>Reports</strong>. Only reports you may run are listed, grouped by type; pinned ones first.",
     "Each says <em>works offline</em> (a saved result) or <em>needs network</em>.",
     "Open one, fill in its options, tap <strong>Run</strong>.", "Pin, share or export the result."],
    "Open a saved result; it shows when it was saved.",
    [["Offline with no saved result", "Run it once with signal; the result is kept."], ["No data", "Check the options (dates, office)."]],
    p("Each report is gated on its own <code>READ_&lt;report&gt;</code> code; a report the user can’t run is not listed."),
    [link("Your day on Home")], design="MIFOSAC-876", build=["MIFOSAC-839"], week="week 3")

feature("sync", "fo", "Work offline and sync", PLANNED,
    "The sync icon tells you at a glance whether everything you recorded has reached the server.",
    [], ["Nothing; this works for everyone."],
    ["Look at the sync icon at the top: offline, syncing, all synced, failed or low storage.",
     "Tap it. The <em>Sync &amp; offline</em> panel shows the last sync time and each waiting change (queued, syncing or failed).",
     "Tap <strong>Sync now</strong> when you have signal, or <strong>Retry</strong> on a failed change.",
     "If the server changed the same record, choose <strong>Keep mine</strong> or <strong>Use server version</strong>.",
     "Discard a failed change only if you are sure; the app asks you to confirm."],
    "Everything you record is kept on the phone until it is sent. Don’t uninstall the app or clear its data while changes are waiting.",
    [["Failed change", "Open it to see why, fix it, and retry."], ["Low storage", "Free space on the phone; the panel shows how much the app uses."]],
    p("Writes go through a queue and replay on reconnect; a refused create is kept as a draft with the server’s reason."),
    [link("Download for offline work"), link("Troubleshooting and FAQ")], design="MIFOSAC-862", build=["MIFOSAC-831"], week="week 1",
    screens=today("offlineSync", "Offline sync", "MIFOSAC-862", 230))

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# 3. ACCESS AND PERMISSIONS
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
page("access", "home", "Access and permissions",
    p("Mifos X decides what each person may do through their <strong>role</strong>, a set of permissions. "
      "The app reads your permissions and shows only what you may do. Nothing is greyed out; it simply isn’t there.") +
    children())

page("cantsee", "access", "I can’t see a button or screen",
    p("If something you expect is missing, find what you see below. Many are <strong>by design</strong>: a field officer "
      "creates and records, and someone else approves.") +
    table(["You can’t…", "Why", "Expected for a field officer?", "Ask your administrator for"], [
        ["See the <strong>Collect</strong> tab", "No collection permission", "No: it should be there", "<code>READ_COLLECTIONSHEET</code>, <code>REPAYMENT_LOAN</code>, <code>DEPOSIT_SAVINGSACCOUNT</code>"],
        ["Take a repayment", "Repayment not in the role", "No: it should be there", "<code>REPAYMENT_LOAN</code>"],
        ["Mark attendance at a meeting", "Attendance not in the role", "No", "<code>SAVEORUPDATEATTENDANCE_MEETING</code>"],
        ["Take a client photo", "Photo not in the role", "No", "<code>CREATE_CLIENTIMAGE</code>"],
        ["See extra client fields", "Data tables not readable", "No", "<code>READ_DATATABLE</code>"],
        ["Approve or activate a loan, client or savings", "Approvals belong to supervisors", "<strong>Yes, by design</strong>", "Nothing: your supervisor does this"],
        ["Disburse a loan or withdraw savings", "Cash work belongs to the cashier", "<strong>Yes, by design</strong>", "Nothing: the cashier does this"],
        ["See <em>Needs my action</em> in Inbox", "Only approvers have it", "<strong>Yes, by design</strong>", "Nothing"],
        ["Find a report", "Each report has its own permission", "Depends", "<code>READ_&lt;report name&gt;</code>"],
        ["Groups or Centres tab in Clients", "Not readable", "No", "<code>READ_GROUP</code> / <code>READ_CENTER</code>"],
    ]) +
    h(2, "What to send your administrator") +
    tip(p("<em>I’m a field officer at [office]. In the app I can’t [what you can’t do]. Please check my role has "
          "[permission from the table]. My username is [username].</em>")) +
    p("Every task page has a <em>Who can do this</em> table. The full list is in " + link("Permission reference") + "."))

# Field officer role recipe
added = [r for r in rows if r["release"] == "R1" and r["field_officer_role"] == "add"]
held = [r for r in rows if r["release"] == "R1" and r["field_officer_role"] == "held"]
page("forole", "access", "Field officer role",
    p(f"The field officer is <strong>maker-only</strong>: creates and records, reads everything, and never approves, "
      f"disburses or activates. Release 1 covers <strong>93 permissions</strong>: {len(held)} the reference role already "
      f"holds, plus {len(added)} added for field collections ({j('MIFOSAC-829')}).") +
    h(2, f"Added in Release 1 ({len(added)})") +
    table(["To do this", "Permission"], [[e(plain(r["code"])), f"<code>{r['code']}</code>"] for r in added]) +
    expand(f"Already held by the reference role ({len(held)})",
           table(["To do this", "Permission"], [[e(plain(r["code"])), f"<code>{r['code']}</code>"] for r in held])) +
    info(p("The role ships as a file you can import, and a demo field-officer user with exactly this role is set up on the demo server. See " + link("Roles and users") + ".")))

by_story = {}
for r in rows:
    if r["release"] in ("R1", "R2", "R3", "R4", "R5"):
        by_story.setdefault((r["release"], r["story"], r["jira"]), []).append(r)
ref = p("Every permission the field app uses, by release and area, with what it lets you do. Generated from the app’s own "
        "permission catalogue, so it matches what the app enforces.")
for rel in ("R1", "R2", "R3", "R4", "R5"):
    groups = [(k, v) for k, v in by_story.items() if k[0] == rel]
    total = sum(len(v) for _, v in groups)
    body = "".join(h(3, f"{e(k[1].title())} · {j(k[2])}") +
                   table(["To do this", "Permission", "In the app"],
                         [[e(plain(r["code"])), f"<code>{r['code']}</code>", e(r["status"])] for r in v])
                   for k, v in sorted(groups, key=lambda kv: kv[0][1]))
    title = {"R1": "Release 1 · Field officer", "R2": "Release 2 · Supervisor", "R3": "Release 3 · Cashier",
             "R4": "Release 4 · Loan servicing", "R5": "Release 5 · Shares, working capital, surveys"}[rel]
    ref += (h(2, f"{title} ({total})") + body) if rel == "R1" else expand(f"{title} ({total})", body)
ref += p("Reports: 81 reports, each gated on its own <code>READ_&lt;report&gt;</code> code (" + j("MIFOSAC-839") + ").")
page("permref", "access", "Permission reference", ref)

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# 4. ADMINISTRATOR GUIDE
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
page("admin", "home", "Administrator guide",
    p("For the person at the institution who connects the app, sets up roles and users, and supports staff. "
      "Technical, but written step by step.") +
    ol([link("Connect your Mifos X server"), link("Roles and users"), link("Devices, app lock and security"), link("Support your users")]) +
    children())

page("adm-server", "admin", "Connect your Mifos X server",
    p("The app talks to your Mifos X (Apache Fineract) server over its API. Each user can add your server in the app; "
      "you give them three things.") +
    table(["Users need", "Example", "Notes"], [
        ["Server address", "<code>https://mifos.example.org</code>", "Must be reachable from where officers work. Use https."],
        ["Tenant ID", "<code>default</code>", "Your Fineract tenant identifier."],
        ["Port and API path", "443 and the standard API path", "Only if you changed the defaults; they sit under Advanced."],
    ]) +
    ol(["Make sure the server answers over https with a trusted certificate. The app refuses untrusted certificates and warns on plain http.",
        "Give officers the address and tenant ID, or set them up on their devices: " + link("Choose or add a server") + ".",
        "Ask one officer to tap <strong>Test connection</strong>. It confirms the server is Mifos X and the tenant exists."]) +
    note(p("Demo instances in the app are published by the Mifos community for trying the app. They are shared, so never use them for real data.")) +
    expand("Branding", p("The institution’s logo, name and colours are read from the server and replace the defaults on the onboarding and sign-in screens.")))

page("adm-roles", "admin", "Roles and users",
    h(2, "1. Create the field officer role") +
    ol(["Import the field-officer role file (" + j("MIFOSAC-829") + "), or create a role with the permissions in " + link("Field officer role") + ".",
        "Do not add approve, activate or disburse permissions to field officers; those belong to supervisors and cashiers."]) +
    h(2, "2. Create each user") +
    ol(["Create the staff member in the right office, and mark them as a loan officer if they manage clients.",
        "Create the user, link it to that staff member, and give it the field officer role.",
        "Assign their clients, groups and centres to the staff member, so <em>my clients</em> and the offline download find them."]) +
    h(2, "3. Check") +
    ol(["Sign in as the new user on a test device.", "Open <strong>Settings › All features</strong> to see every feature by role and what this user has.",
        "Compare with " + link("I can’t see a button or screen") + "."]) +
    tip(p("Try roles first on a demo server with <em>Try as field officer</em> (" + link("Try it on a demo server") + ").")))

page("adm-security", "admin", "Devices, app lock and security",
    table(["Area", "How it works", "What you can set"], [
        ["App lock", "Passcode plus fingerprint or face. Locks after 5 seconds in the background, after inactivity (default 5 minutes) and on every start.", "A stricter policy that users can’t loosen."],
        ["Lost phone", "Data on the device is encrypted; after five wrong passcodes the user is signed out.", "Disable the user in Mifos X to stop any further sync."],
        ["Screen privacy", "Content hidden in the app switcher; screenshots of sensitive screens blocked on Android.", "Nothing to set."],
        ["Privacy", "Usage analytics and crash reports are off unless the user turns them on. No client, loan or savings data is ever sent.", "Users choose in Settings › Privacy."],
        ["Permissions on the phone", "Location, camera and notifications are asked one at a time, with a reason; refusing never blocks work.", "Your device-management policy can pre-grant them."],
    ]) +
    p(f"Design {j('MIFOSAC-859')} · build {j('MIFOSAC-728')}, {j('MIFOSAC-730')}, {j('MIFOSAC-433')}, {j('MIFOSAC-718')} (passcode hashing), {j('MIFOSAC-719')} (certificate pinning)."))

page("adm-support", "admin", "Support your users",
    table(["Officer says", "Check"], [
        ["“I can’t see X”", link("I can’t see a button or screen") + ", then the user’s role."],
        ["“My changes didn’t go”", "Ask them to open Sync &amp; offline and read the failed change. A refused create is kept as a draft with the server’s reason."],
        ["“It says changed on the server”", "Someone else updated the record. They choose Keep mine or Use server version."],
        ["“I can’t sign in”", "Server address and tenant, account locked, or first sign-in without signal."],
        ["“Wrong office or no clients”", "The user’s staff link, office, and assigned centres."],
    ]) + p("More: " + link("Troubleshooting and FAQ") + "."))

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# 5-9. TRAINING, CARDS, TROUBLESHOOTING, GLOSSARY, RELEASE NOTES
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
page("trainer", "home", "Trainer kit",
    p("A half-day session for new field officers, run on a demo server so nobody touches real data.") +
    h(2, "Before the session") +
    ul(["Each trainee has the app installed on their own phone.", "A demo instance is reachable (" + link("Try it on a demo server") + ").",
        "One printed " + link("Quick reference cards") + " card per trainee.", "Wi-Fi in the room for the first download; then turn it off to practise offline."]) +
    h(2, "Session plan (4 hours)") +
    table(["Time", "Module", "Pages", "Practice"], [
        ["0:00–0:20", "What the app is", link("What the app does"), "Find the five sections."],
        ["0:20–0:45", "Getting started", f"{link('Start the app for the first time')} · {link('Try it on a demo server')} · {link('Lock the app')}", "Onboarding, sign in as field officer, set a passcode."],
        ["0:45–1:15", "Your day", f"{link('Your day on Home')} · {link('Find anything')}", "Find the next stop; find a client by account number."],
        ["1:15–2:00", "Clients", f"{link('Client profile')} · {link('Register a client')}", "Register a client with photo and ID (demo data)."],
        ["2:00–2:15", "Break", "", ""],
        ["2:15–3:00", "Collect, offline", f"{link('Download for offline work')} · {link('Run a collection sheet')} · {link('Take a loan repayment')}", "Turn off Wi-Fi, run a full collection sheet, take one repayment."],
        ["3:00–3:20", "Sync", link("Work offline and sync"), "Turn Wi-Fi on; watch changes sync; fix one failed change."],
        ["3:20–3:40", "Loans, savings, Inbox", f"{link('Apply for a loan')} · {link('Inbox: waiting for approval')}", "Submit a loan application and follow it in Inbox."],
        ["3:40–4:00", "Check and close", link("I can’t see a button or screen"), "The check below; sign-off."],
    ]) +
    h(2, "Check (pass = all correct)") +
    ol(["Where do you see who approves your loan application?", "You collected with no signal. How do you know it reached the server?",
        "A button you need is missing. What do you send your administrator?", "What happens after five wrong passcodes?",
        "Can you approve a loan as a field officer? Why?"]) +
    expand("Answers", ol(["Inbox, on the item’s timeline.", "The sync icon shows all synced; the Sync &amp; offline panel has no waiting changes.",
        "The message on the " + link("I can’t see a button or screen") + " page, with the permission.", "You are signed out and sign in fully; data and waiting changes are kept.",
        "No. A supervisor approves; the field officer creates and records."])) +
    h(2, "Sign-off") +
    table(["Name", "Office", "Date", "Passed check", "Trainer"], [["", "", "", "", ""]] * 3))

page("cards", "home", "Quick reference cards",
    p("One page per role, to print and keep in the bag.") +
    h(2, "Field officer") +
    table(["Every day", "How"], [
        ["Before leaving", "Sync icon › Download today"],
        ["Next meeting", "Home › Next stop › Directions"],
        ["At the meeting", "Start collection › attendance › amounts › Submit"],
        ["One repayment", "Client › Repay › Due / Full / Other › Confirm"],
        ["New client", "Create › New client › steps › Submit"],
        ["What’s pending", "Inbox › Submitted by me"],
        ["Back in signal", "Sync icon › all synced?"],
    ]) +
    table(["Sync icon", "Means"], [["Offline", "Working on the phone; changes wait."], ["Syncing", "Sending now."],
        ["All synced", "Everything reached the server."], ["Failed", "Open the panel and Retry."], ["Low storage", "Free space on the phone."]]) +
    p("Missing a button? " + link("I can’t see a button or screen") + "."))

page("faq", "home", "Troubleshooting and FAQ",
    h(2, "Signing in") + table(["Problem", "What to do"], [
        ["Wrong password, but it is right", "Check the server and tenant (" + link("Choose or add a server") + ")."],
        ["Account locked", "Your administrator unlocks it."], ["No signal on first sign-in", "The first sign-in on a device needs signal."]]) +
    h(2, "Sync") + table(["Problem", "What to do"], [
        ["A change failed", "Sync &amp; offline › open the change › fix › Retry."],
        ["Changed on the server", "Keep mine or Use server version."],
        ["Changes waiting a long time", "Check signal; tap Sync now. Never clear the app’s data while changes wait."]]) +
    h(2, "Phone") + table(["Problem", "What to do"], [
        ["Camera or location not working", "The app tells you how to allow it in your phone’s Settings."],
        ["Map is blank offline", "Map backgrounds need signal; use the list."],
        ["Low storage", "Download fewer days or free space."]]) +
    h(2, "Questions") +
    expand("Is my clients’ information sent anywhere else?", p("No. It goes only to your institution’s Mifos X server. Analytics and crash reports, if you turn them on, never include client, loan or savings data.")) +
    expand("What if I lose my phone?", p("The app is locked and its data encrypted. Tell your administrator so they can disable your user.")) +
    expand("Why can’t I approve?", p("Approvals belong to supervisors. See " + link("I can’t see a button or screen") + ".")) +
    expand("Can I use the app on a computer?", p("Yes: macOS, Windows, Linux and the web. Field collection and offline work are best on the phone.")))

page("glossary", "home", "Glossary",
    table(["Word", "Meaning"], [
        ["Centre", "A place and time where several groups meet regularly, usually weekly, to repay and save."],
        ["Group", "Clients who borrow and meet together, often guaranteeing each other."],
        ["JLG (joint liability group)", "A group whose members are jointly responsible for each other’s loans."],
        ["Collection sheet", "The list of what every member of a meeting should pay, used to record attendance and payments."],
        ["Instalment", "One scheduled repayment."], ["Outstanding", "What is still owed on a loan."],
        ["Overdue / in arrears", "A payment that was due and not made."],
        ["Disbursement", "Paying the loan amount out to the client."], ["Tranche", "One part of a loan paid out in several parts."],
        ["Re-age", "Moving overdue instalments to later dates."], ["Re-amortize", "Spreading what is overdue across the remaining instalments."],
        ["Interest pause", "A period when interest doesn’t run, for example after a disaster."],
        ["Guarantor", "A person who promises to repay if the client can’t."], ["Collateral", "Something of value pledged against the loan."],
        ["Recurring deposit", "A savings account with a fixed regular deposit."],
        ["KYC identifier", "An ID document recorded for the client (Know Your Customer)."],
        ["Data table", "Extra fields your institution added to clients, loans or savings."],
        ["Maker-checker", "One person makes a change and another approves it."],
        ["Role / permission", "What a user may do in Mifos X. A role is a set of permissions."],
        ["Tenant", "One institution’s data on a Mifos X server."], ["Sync", "Sending what you recorded on the phone to the server, and getting updates back."],
    ]))

page("notes-rel", "home", "Release notes",
    h(2, "1.0 · Field officer (in progress, ships by 31 December 2026)") +
    table(["Feature", "Status"], [
        ["Onboarding per platform, permissions and privacy (" + link("Start the app for the first time") + ")", lozenge(*BUILT)],
        ["Sign-in, server choice and demo instances, first download", lozenge(*PLANNED)],
        ["App lock with fingerprint or face", lozenge(*PLANNED)],
        ["Home, search, Create, sync panel", lozenge(*PLANNED)],
        ["Clients, groups and centres", lozenge(*PLANNED)],
        ["Collect: route, collection sheet, repayment", lozenge(*PLANNED)],
        ["Loans, savings, notes and documents", lozenge(*PLANNED)],
        ["Inbox and reports", lozenge(*PLANNED)],
    ]) + p("Each release adds its notes here, with screenshots."))

page("roles", "home", "Other roles and what is coming",
    p("After the field officer, one role ships each month. Each gets its own guide section when it ships.") +
    table(["Release", "Role", "Stories"], [
        ["1.1 · January 2027", "Supervisor and approvals", " · ".join(j(k) for k in ["MIFOSAC-841", "MIFOSAC-842", "MIFOSAC-843", "MIFOSAC-844", "MIFOSAC-845"])],
        ["1.2 · February 2027", "Cash, disbursal and transfers", " · ".join(j(k) for k in ["MIFOSAC-846", "MIFOSAC-847", "MIFOSAC-848", "MIFOSAC-849"])],
        ["1.3 · March 2027", "Loan servicing and recovery", " · ".join(j(k) for k in ["MIFOSAC-850", "MIFOSAC-851", "MIFOSAC-852", "MIFOSAC-853"])],
        ["1.4 · April 2027", "Shares, working capital and surveys", " · ".join(j(k) for k in ["MIFOSAC-854", "MIFOSAC-855", "MIFOSAC-856"])],
    ]) + p("The permissions for each are in " + link("Permission reference") + "."))

page("partner", "home", "Partner guide",
    banner(PLANNED) + p("For partners who ship the app under their own brand. Written with the rebrand work in 1.2 (" + j("MIFOSAC-808") + ", " + j("MIFOSAC-810") + ").") +
    ul(["Your name, logo, colours and app identity.", "The <em>Powered by Mifos Initiative</em> mark, which stays in every version (" + j("MIFOSAC-809") + ").",
        "Publishing to the app stores under your account."]))

page("dev", "home", "Developer guide",
    p(f"The code is open source at <a href=\"{REPO}\">{REPO}</a>. Architecture and the generated API reference live in the repository’s "
      f"<a href=\"{REPO}/tree/dev/docs\">docs</a> folder.") +
    ul(["Kotlin Multiplatform with Compose: one code base for Android, iOS, desktop and web.",
        "Offline first: every read goes through a local store; every write is queued and replayed.",
        "Every feature is gated by its Mifos X permission; the catalogue is the single source of truth.",
        "<strong>A feature is done when its guide pages ship with it.</strong> Add or update the task page and its screenshots in the same pull request."]) +
    p("Design: " + f'<a href="{STITCH}">Stitch project</a>' + " · Plan: " + link(PLAN_PAGE, "Field Operations 1.0 plan") + "."))

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# YOUR ACCOUNT (today's app, from journeys/field-officer-checks-account.yaml)
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
feature("account", "fo", "Your account and password", TODAY,
    "Check whose account and which server the app is using, and change your password, without being signed out.",
    [], ["Signed in, with signal (changing the password needs the server)."],
    ["On Home, tap your initials at the top right. Your profile opens.",
     "Check your name, username, role and office, and the server and tenant you are connected to (with <em>Live</em> when it is reachable).",
     "Tap <strong>Change password</strong>. Type the new password twice.",
     "Tap <strong>Save password</strong>. You see <em>Password changed</em> and stay signed in."],
    "You can see your profile offline, from your last sign-in. Change password is turned off, with the reason shown.",
    [["<em>Passwords do not match</em>", "Retype the second password; Save stays off until they match."],
     ["The server refuses the password", "Its rule is shown under the fields. Your old password still works."],
     ["Someone else’s name is shown", "You are on a shared phone signed in as someone else. Sign out and sign in as yourself."]],
    p("The password must meet the server’s password policy. After a change, the app keeps working with the new session; no sign-in prompt."),
    [link("Sign in"), link("Journey: check your account and change your password")],
    screens=today("profile", "your profile"))

# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
# END-TO-END JOURNEYS
# ═════════════════════════════════════════════════════════════════════════════════════════════════════════════
def journey(key, title, status, goal, who_, before, steps, other_ways, related, lead=""):
    b = info(p(" · ".join([lozenge(*status), f"<strong>Who:</strong> {who_}"]))) + p(f"<strong>{goal}</strong>") + lead
    b += h(2, "Before you start") + ul(before)
    rows = [[str(i + 1), where, do, see, img(shot, 150) if shot else ""] for i, (where, do, see, shot) in enumerate(steps)]
    b += h(2, "Step by step") + table(["#", "Where", "What you do", "What you should see", "Screen"], rows)
    if other_ways:
        b += h(2, "If it goes another way") + table(["When", "What happens, and what to do"], other_ways)
    b += h(2, "Related") + ul(related)
    page(key, "journeys", title, b)

page("journeys", "home", "End-to-end journeys",
    p("Real pieces of work from start to finish, across features and, where it takes more than one person, across "
      "roles. Each step says where you are, what you do and what you should see, so you always know you are on track. "
      "Trainers can use each journey as a practice exercise on a demo server.") +
    table(["Journey", "Who", "Status"], [
        [link("Journey: set up a new field officer"), "Administrator, then the officer", lozenge(*TODAY)],
        [link("Journey: first run"), "Field officer", lozenge(*BUILT)],
        [link("Journey: sign in and reach your clients"), "Field officer", lozenge(*TODAY)],
        [link("Journey: sync a centre before going to the field"), "Field officer", lozenge(*TODAY)],
        [link("Journey: a day in the field"), "Field officer", lozenge(*PLANNED)],
        [link("Journey: from new client to first repayment"), "Field officer, supervisor, cashier", lozenge(*PLANNED)],
        [link("Journey: review a loan’s documents"), "Field officer", lozenge(*TODAY)],
        [link("Journey: check your account and change your password"), "Field officer", lozenge(*TODAY)],
    ]) + LEGEND + children())

D1 = lambda n: f"d1-{n}-phone.png"
journey("j-setup", "Journey: set up a new field officer", TODAY,
    "An institution gives a new officer a working, secure app with exactly the right access.",
    "the administrator (steps 1–4), then the new officer (steps 5–9)",
    ["Administrator access to Mifos X.", "The officer’s phone with the app installed."],
    [("Mifos X", "Create the field officer role, or import it (" + j("MIFOSAC-829") + ")", "The role has the permissions in " + link("Field officer role"), None),
     ("Mifos X", "Create the staff member in the right office, as a loan officer", "The officer appears in the office’s staff", None),
     ("Mifos X", "Create the user, linked to the staff member, with the field officer role", "The user can sign in", None),
     ("Mifos X", "Assign the officer’s centres, groups and clients to that staff member", "They show as the officer’s", None),
     ("App", "Open the app the first time", "<em>Work anywhere, even offline</em>", D1("01-intro-offline")),
     ("App", "Allow location, camera and notifications; make the privacy choice", "<em>Before you start</em>, then <em>Your privacy</em>", D1("05-permissions")),
     ("App", "Check the server shown on sign-in; sign in", "Your institution’s server and tenant", cur("signin", "empty")),
     ("App", "Set a passcode and fingerprint or face unlock", "The app locks when you leave it", None),
     ("App", "Download your centres for offline work", "Home shows your day", cur("home", "content"))],
    [["Something is missing in the app", link("I can’t see a button or screen") + " names the missing permission."],
     ["Sign-in fails with a correct password", "The server or tenant on the sign-in screen is wrong; see " + link("Choose or add a server") + "."]],
    [link("Roles and users"), link("Start here")],
    lead=note(p("Steps 8 and 9 use the Release 1 app lock and download (" + j("MIFOSAC-859") + ", " + j("MIFOSAC-862") + ")."))
)

journey("j-first", "Journey: first run", BUILT,
    "The first time the app opens on a device, the officer learns what it does, grants what it needs and chooses what to share.",
    "every new user, once per device",
    ["A fresh install of the app."],
    [("Onboarding", "Open the app", "<em>Work anywhere, even offline</em>, page 1 of 4", D1("01-intro-offline")),
     ("Onboarding", "Tap Next", "<em>Your day, planned</em>", D1("02-intro-planned")),
     ("Onboarding", "Tap Next", "<em>Capture on the spot</em>", D1("03-intro-capture")),
     ("Onboarding", "Tap Next", "<em>Only what your role needs</em> and <em>Get started</em>", D1("04-intro-role")),
     ("Before you start", "Allow, or Not now, for each permission", "Each one turns into a check when allowed", D1("05-permissions")),
     ("Your privacy", "Leave both switches off, or turn one on", "Both start off; the note says no client data is ever sent", D1("12-privacy")),
     ("Your privacy", "Tap Continue without sharing (or Allow and get started)", "Sign-in opens; next time the app goes straight to sign-in", cur("signin", "empty"))],
    [["You tap Skip on page 1", "You go straight to <em>Before you start</em>; nothing is saved yet."],
     ["Your institution uses another server", "Tap <em>Connect to your Mifos instance</em> on the privacy page."],
     ["You press Back on page 1", "The app closes; onboarding shows again next time."],
     ["<em>Couldn’t save your choices</em>", "Tap again; nothing counts as consent until it is saved."]],
    [link("Start the app for the first time"), link("Sign in")])

journey("j-signin", "Journey: sign in and reach your clients", TODAY,
    "The officer signs in and sees real client data, proving the account works for everything that follows.",
    "every user, every day",
    ["Your username and password.", "Signal."],
    [("Sign in", "Check the server shown at the top", "The host and tenant you work on", cur("signin", "empty")),
     ("Sign in", "Type your username exactly, then your password", "The username as typed (no automatic capital); the password hidden", None),
     ("Sign in", "Tap Sign in", "A progress overlay; the button can’t be pressed twice", cur("signin", "submitting")),
     ("Home", "Wait", "Home with today’s collections and your work", cur("home", "content")),
     ("Clients", "Open Clients", "Your real clients load", cur("clientList", "content"))],
    [["The server is wrong", "Tap the server at the top, correct it, come back."],
     ["Username or password too short", "A message on that field only; nothing is sent.", ],
     ["Wrong username or password", "A message; both fields keep what you typed."],
     ["No signal", "An offline message, different from a wrong password."],
     ["Too many failed tries", "Sign-in is locked; the banner says when it clears."],
     ["You signed in before and use fingerprint", "Fingerprint is offered above the form; the form still works."]],
    [link("Sign in"), link("Troubleshooting and FAQ")],
    lead=gallery([("Field error", cur("signin", "validation-error")), ("Rejected", cur("signin", "transport-error")),
                  ("Offline", cur("signin", "offline")), ("Locked out", cur("signin", "locked-out"))], 200))

journey("j-sync", "Journey: sync a centre before going to the field", TODAY,
    "On the office Wi-Fi, put a centre on the phone; then open it in a village with no signal.",
    "field officer, each morning before a meeting",
    ["Signed in, with signal.", "The centre is not on the phone yet."],
    [("Settings", "Tap Offline sync", "Counts of centres, groups and clients on the phone", cur("offlineSync", "content")),
     ("Offline sync", "Tap Add records; pick the centre; tap Download", "The centre appears as <em>Waiting to sync</em>", None),
     ("Offline sync", "Watch", "The centre shows <em>Syncing…</em> with a percentage", cur("offlineSync", "syncing")),
     ("Offline sync", "Wait for it to finish", "<em>Synced just now</em>; its groups and clients are added", cur("offlineSync", "content")),
     ("Offline sync", "Turn on airplane mode", "An offline banner; every record is still listed", cur("offlineSync", "offline")),
     ("Centre", "Open the centre", "The centre, a group, a client, a loan and a document all open", cur("centerList", "offline")),
     ("Sync &amp; Drafts", "Record a repayment offline, then open Sync &amp; Drafts", "The repayment waits there as a draft to upload", None)],
    [["Part of the download was refused", "The result names what failed and why; <em>Retry failed</em> re-runs only that.", ],
     ["The app is closed mid-download", "When you reopen it, the download carries on; it never restarts from zero."]],
    [link("Download for offline work"), link("Work offline and sync")],
    lead=gallery([("Some parts failed", cur("offlineSync", "partial-failure"))], 300))

journey("j-day", "Journey: a day in the field", PLANNED,
    "From the morning download to the evening sync: a full collection day, mostly without signal.",
    "field officer",
    ["Signed in, app lock set.", "Office Wi-Fi in the morning."],
    [("Sync &amp; offline", "Download today’s centres", "Last download time and size", cur("offlineSync", "content")),
     ("Home", "Read Next stop and Needs attention", "Your first meeting; overdue clients", cur("home", "content")),
     ("Collect", "Open the route; tap Directions", "Stops in route order, with amounts", None),
     ("Collection sheet", "Mark attendance; check amounts; Submit", "Saved on the phone; <em>will sync</em>", None),
     ("Client", "Take one extra repayment", "Receipt marked <em>not synced yet</em>", None),
     ("Clients", "Register a client met at the meeting", "Waiting for activation", None),
     ("Sync icon", "Back in signal: Sync now", "All synced; nothing waiting", None)],
    [["A change fails to sync", link("Work offline and sync") + ": open it, fix, Retry."], ["Cash doesn’t match", "Check the highlighted short payments on the sheet summary."]],
    [link("Collect"), link("Run a collection sheet"), link("Work offline and sync")],
    lead=note(p("Uses the Release 1 Collect section (" + j("MIFOSAC-837") + "). Until it ships, the screens shown are today’s Home and Offline sync.")))

journey("j-client", "Journey: from new client to first repayment", PLANNED,
    "How a new client becomes a borrower, and who does each step.",
    "field officer, supervisor and cashier",
    ["The client with their ID.", "A supervisor and a cashier in the same office."],
    [("Field officer · Clients", "Register the client with photo and ID", "Waiting for activation", cur("clientList", "content")),
     ("Supervisor · Inbox", "Activate the client", "The client is Active", None),
     ("Field officer · Client", "Apply for a loan", "Submitted; the app names who approves next", None),
     ("Supervisor · Inbox", "Approve the loan", "Approved, waiting for disbursal", None),
     ("Cashier", "Disburse the loan", "Active; the schedule starts", None),
     ("Field officer · Collect", "Collect the first instalment at the meeting", "Receipt; outstanding goes down", None)],
    [["Rejected at approval", "The officer’s Inbox shows the reason and what to fix."]],
    [link("Register a client"), link("Apply for a loan"), link("Inbox: waiting for approval"), link("Other roles and what is coming")],
    lead=note(p("Activation and approval arrive in the app in 1.1 (" + j("MIFOSAC-841") + ", " + j("MIFOSAC-843") + "), and disbursal in 1.2 ("
                + j("MIFOSAC-846") + "). Until then the supervisor and cashier do these steps in the Mifos X web app; the field officer’s steps are the same.")))

journey("j-docs", "Journey: review a loan’s documents", TODAY,
    "Before a visit, find the signed contract, keep a copy on the phone, then add a photo taken on site.",
    "field officer",
    ["Signed in, with signal.", "The loan open (Loan › Documents)."],
    [("Documents", "Open the loan’s documents", "The list with a count and an <em>Upload documents</em> button", cur("documents", "content")),
     ("Documents", "Search for the contract", "Only the matching document remains", None),
     ("Documents", "Tap Download on it", "<em>Saved …</em>, only once the file is really on the phone", None),
     ("Documents", "Open a card’s More menu", "Edit details, Replace file, Delete; no delete icon on cards", None),
     ("Documents", "Tap Delete, then Cancel", "The sheet names the document; it is still listed after Cancel", None),
     ("Upload", "Tap Upload documents; pick the photo; add a description; send", "The name fills in from the file; the list shows one more document", None)],
    [["The download fails", "<em>Couldn’t download …</em>, never a false success."], ["No permission to delete", "The document stays, and the message says you don’t have permission."],
     ["The server refuses the upload", "The form shows why and keeps what you entered."], ["Offline", "A banner; saved documents still open; no upload."]],
    [link("Notes and documents")],
    lead=gallery([("Offline", cur("documents", "offline")), ("Empty", cur("documents", "empty"))], 200))

journey("j-account", "Journey: check your account and change your password", TODAY,
    "On a shared phone, make sure it is your account and the right server, then set your own password.",
    "field officer",
    ["Signed in, with signal."],
    [("Home", "Tap your initials", "Your profile, with a back arrow", cur("home", "content")),
     ("Profile", "Read who you are and where you are connected", "Your name, username, role, office; the server, <em>Live</em> and tenant", cur("profile", "content")),
     ("Profile", "Tap Change password; type two different passwords", "<em>Passwords do not match</em>; Save stays off", cur("profile", "change-password")),
     ("Profile", "Type a valid password twice; Save password", "<em>Password changed</em>", None),
     ("Home", "Go back and pull to refresh", "Home reloads; no sign-in prompt", None)],
    [["The server refuses the password", "Its rule is shown; the old password still works."], ["Offline", "Your identity from sign-in; Change password off, with the reason."]],
    [link("Your account and password")])

json.dump(pages, open(sys.argv[2], "w"), ensure_ascii=False)
print(len(pages), "pages")
