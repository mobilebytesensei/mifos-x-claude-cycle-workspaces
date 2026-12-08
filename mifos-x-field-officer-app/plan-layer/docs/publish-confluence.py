import json, subprocess, sys, urllib.parse, re
D = sys.argv[1]; pages = json.load(open(f"{D}/pages.json"))
J = ["bash", "core/scripts/jira-api.sh", "--ws", "mifos-x", "--site", "therajanmaurya.atlassian.net"]
def call(*a):
    r = subprocess.run(J + list(a), capture_output=True, text=True); return r.returncode, r.stdout, r.stderr
ids = {None: "295026"}; out = []; made = upd = 0
for p in pages:
    rc, so, se = call("GET", f"/wiki/api/v2/spaces/294914/pages?title={urllib.parse.quote(p['title'])}")
    ex = json.loads(so)["results"] if rc == 0 else []
    body = {"spaceId": "294914", "status": "current", "title": p["title"], "parentId": ids[p["parent"]],
            "body": {"representation": "storage", "value": p["body"]}}
    if ex:
        body.update({"id": ex[0]["id"], "version": {"number": ex[0]["version"]["number"] + 1, "message": "screens and end-to-end journeys"}})
        json.dump(body, open(f"{D}/req.json", "w")); rc, so, se = call("PUT", f"/wiki/api/v2/pages/{ex[0]['id']}", f"{D}/req.json"); upd += 1
    else:
        json.dump(body, open(f"{D}/req.json", "w")); rc, so, se = call("POST", "/wiki/api/v2/pages", f"{D}/req.json"); made += 1
    if rc: print("FAIL", p["title"], se[:400]); sys.exit(1)
    ids[p["key"]] = json.loads(so)["id"]; out.append((p["key"], ids[p["key"]], p["title"]))
json.dump(out, open(f"{D}/ids.json", "w")); print(f"created {made}, updated {upd}")
# verify render
issues = 0
for key, pid, title in out:
    rc, so, se = call("GET", f"/wiki/api/v2/pages/{pid}?body-format=view")
    v = json.loads(so)["body"]["view"]["value"]
    want = len(re.findall(r'<ac:image', next(x for x in pages if x["key"] == key)["body"]))
    got = len(re.findall(r'<img[^>]+confluence-embedded-image', v))
    errs = re.findall(r'(Unknown macro|Unable to render|unresolved-link|createpage\.action|Error rendering macro)', v)
    if errs or got < want: issues += 1; print("ISSUE", title, f"images {got}/{want}", errs[:2])
print("verified", len(out), "pages; issues", issues)
