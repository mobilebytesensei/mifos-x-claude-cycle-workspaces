// scripts/sync-legal.mjs — refresh content/legal/<app>/<page>.md from each app's own repository.
//
// Runs before every build (`prebuild` in package.json). The sources are content/legal/sources.yaml.
// A page that cannot be fetched — or whose source is OLDER (by effective date) than the committed copy,
// i.e. the app has not merged its update yet — keeps the committed copy and the build warns — unless
// LEGAL_SYNC_STRICT=1 (set it on the deploy build), where a policy the site cannot confirm is current
// fails the build instead of publishing a possibly stale one.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import yaml from "js-yaml";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const LEGAL = path.join(ROOT, "content", "legal");
const PAGES = new Set(["privacy", "terms"]);
const strict = process.env.LEGAL_SYNC_STRICT === "1";

// The date a legal page takes effect: "**Effective date:** …" (generated) or "**Last updated**: …".
// Null when the page states none, or the date does not parse.
function effectiveDate(md) {
  const m = md.match(/\*\*(?:Effective date|Last updated)\*?\*?:?\*?\*?\s*([^\n]+)/i);
  const t = m ? Date.parse(m[1].replace(/\*/g, "").trim()) : NaN;
  return Number.isNaN(t) ? null : t;
}

const sourcesFile = path.join(LEGAL, "sources.yaml");
const sources = fs.existsSync(sourcesFile) ? yaml.load(fs.readFileSync(sourcesFile, "utf8")) || {} : {};

let failed = 0;
for (const [app, pages] of Object.entries(sources)) {
  for (const [page, url] of Object.entries(pages || {})) {
    if (!PAGES.has(page)) throw new Error(`[sync-legal] ${app}.${page}: page must be privacy or terms`);
    const dest = path.join(LEGAL, app, `${page}.md`);
    try {
      const res = await fetch(url, { signal: AbortSignal.timeout(15000) });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const text = await res.text();
      if (!text.startsWith("# ")) throw new Error("response is not a Markdown document");
      const current = fs.existsSync(dest) ? fs.readFileSync(dest, "utf8") : null;
      const older = current !== null && effectiveDate(text) !== null && effectiveDate(current) !== null
        && effectiveDate(text) < effectiveDate(current);
      if (older) {
        // Never publish an older policy over a newer one: the committed copy is ahead of the app's
        // default branch (its update is not merged yet). It becomes current once that merges.
        failed++;
        console.warn(`[sync-legal] ${app}/${page}: ${url} is older than the committed copy — keeping the committed copy until the app's update is merged`);
        continue;
      }
      if (current === text) {
        console.log(`[sync-legal] ${app}/${page}: current`);
      } else {
        fs.mkdirSync(path.dirname(dest), { recursive: true });
        fs.writeFileSync(dest, text);
        console.log(`[sync-legal] ${app}/${page}: updated from ${url}`);
      }
    } catch (e) {
      failed++;
      console.warn(`[sync-legal] ${app}/${page}: could not fetch ${url} (${e.message}) — keeping the committed copy`);
    }
  }
}
if (failed && strict) {
  console.error(`[sync-legal] ${failed} page(s) could not be confirmed current and LEGAL_SYNC_STRICT=1`);
  process.exit(1);
}
