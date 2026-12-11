// Generates the 11 onboarding hero OVERLAY Lotties (D1, MIFOSAC-857).
// Each overlay is transparent, sized to its key frame (1200x896; web_role 896x1200), 30 fps, 4 s loop,
// and only draws the moving accents; the Stitch illustration underneath is the key frame.
// Usage: deno run -A gen.ts <outDir>

type V = number[];
const FR = 30, OP = 120;
const INDIGO: V = [0.263, 0.22, 0.792, 1];
const EMERALD: V = [0.02, 0.588, 0.412, 1];
const AMBER: V = [0.851, 0.467, 0.024, 1];
const WHITE: V = [1, 1, 1, 1];

const st = (k: unknown) => ({ a: 0, k });
const ease = (n: number) => ({ i: { x: Array(n).fill(0.33), y: Array(n).fill(1) }, o: { x: Array(n).fill(0.67), y: Array(n).fill(0) } });
function anim(frames: Array<[number, V]>) {
  const n = frames[0][1].length;
  return { a: 1, k: frames.map(([t, s], idx) => idx === frames.length - 1 ? { t, s } : { t, s, ...ease(n) }) };
}
const tr = () => ({ ty: "tr", p: st([0, 0]), a: st([0, 0]), s: st([100, 100]), r: st(0), o: st(100), sk: st(0), sa: st(0) });
const ellipse = (w: number, h = w) => ({ ty: "el", d: 1, p: st([0, 0]), s: st([w, h]) });
const fill = (c: V, o: unknown = st(100)) => ({ ty: "fl", c: st(c), o, r: 1 });
const stroke = (c: V, w: number, o: unknown = st(100)) => ({ ty: "st", c: st(c), o, w: st(w), lc: 2, lj: 2, ml: 4 });
const path = (v: V[], closed = false) => ({ ty: "sh", ks: st({ i: v.map(() => [0, 0]), o: v.map(() => [0, 0]), v, c: closed }) });
const group = (nm: string, it: unknown[]) => ({ ty: "gr", nm, it: [...it, tr()] });

let ind = 0;
function layer(nm: string, p: unknown, shapes: unknown[], s: unknown = st([100, 100, 100]), o: unknown = st(100)) {
  return { ddd: 0, ind: ++ind, ty: 4, nm, sr: 1, ks: { o, r: st(0), p, a: st([0, 0, 0]), s }, ao: 0, shapes, ip: 0, op: OP, st: 0, bm: 0 };
}

/** Soft ring that grows and fades — "sync / attention" pulse. */
function pulse(nm: string, x: number, y: number, d: number, c: V, t0 = 0, dur = 45, w = 8) {
  return layer(nm, st([x, y, 0]), [group(nm, [ellipse(d), stroke(c, w)])],
    anim([[t0, [70, 70, 100]], [t0 + dur, [150, 150, 100]], [OP, [150, 150, 100]]]),
    anim([[t0, [0]], [t0 + 4, [70]], [t0 + dur, [0]], [OP, [0]]]));
}

/** Filled check badge that pops in, holds, and fades before the loop restarts. */
function check(nm: string, x: number, y: number, d: number, c: V, t0: number) {
  const r = d / 2;
  const tick = path([[-r * 0.42, 0], [-r * 0.1, r * 0.32], [r * 0.45, -r * 0.3]]);
  return layer(nm, st([x, y, 0]), [group("tick", [tick, stroke(WHITE, Math.max(3, d * 0.11))]), group("badge", [ellipse(d), fill(c)])],
    anim([[t0, [0, 0, 100]], [t0 + 8, [115, 115, 100]], [t0 + 13, [100, 100, 100]], [OP - 12, [100, 100, 100]], [OP - 4, [80, 80, 100]], [OP, [80, 80, 100]]]),
    anim([[t0, [0]], [t0 + 4, [100]], [OP - 12, [100]], [OP - 4, [0]], [OP, [0]]]));
}

/** Dot that travels along a polyline, with a soft halo. */
function travel(nm: string, pts: V[], c: V, t0: number, t1: number, d = 22) {
  const seg = pts.length - 1;
  const frames: Array<[number, V]> = pts.map((pt, i) => [t0 + ((t1 - t0) * i) / seg, [pt[0], pt[1], 0]]);
  frames.push([OP, [pts[seg][0], pts[seg][1], 0]]);
  const p = { a: 1, k: frames.map(([t, s], i) => i === frames.length - 1 ? { t, s } : { t, s, i: { x: [0.5, 0.5, 0.5], y: [0.5, 0.5, 0.5] }, o: { x: [0.5, 0.5, 0.5], y: [0.5, 0.5, 0.5] } }) };
  return layer(nm, p, [group("dot", [ellipse(d), fill(c)]), group("halo", [ellipse(d * 2.2), fill(c, st(25))])],
    st([100, 100, 100]), anim([[t0 - 4, [0]], [t0, [100]], [t1 + 10, [100]], [t1 + 20, [0]], [OP, [0]]]));
}

/** Viewfinder corner brackets that "focus" (shrink onto the target), then a soft shutter flash. */
function viewfinder(nm: string, x: number, y: number, w: number, h: number, c: V, t0: number) {
  const L = Math.min(w, h) * 0.28, hw = w / 2, hh = h / 2;
  const corners = [
    [[-hw, -hh + L], [-hw, -hh], [-hw + L, -hh]], [[hw - L, -hh], [hw, -hh], [hw, -hh + L]],
    [[hw, hh - L], [hw, hh], [hw - L, hh]], [[-hw + L, hh], [-hw, hh], [-hw, hh - L]],
  ] as V[][];
  const frame = layer(nm, st([x, y, 0]), [group("corners", [...corners.map((cv) => path(cv)), stroke(c, 7)])],
    anim([[t0, [125, 125, 100]], [t0 + 18, [100, 100, 100]], [OP - 10, [100, 100, 100]], [OP, [100, 100, 100]]]),
    anim([[t0, [0]], [t0 + 6, [100]], [OP - 10, [100]], [OP, [0]]]));
  const flash = layer(nm + "-flash", st([x, y, 0]), [group("flash", [{ ty: "rc", d: 1, p: st([0, 0]), s: st([w, h]), r: st(12) }, fill(WHITE)])],
    st([100, 100, 100]), anim([[t0 + 22, [0]], [t0 + 25, [65]], [t0 + 34, [0]], [OP, [0]]]));
  return [frame, flash];
}

function lottie(nm: string, w: number, h: number, layers: unknown[]) {
  return { v: "5.7.4", fr: FR, ip: 0, op: OP, w, h, nm, ddd: 0, assets: [], layers };
}

// Coordinates are in key-frame pixels (see heroes/*.webp). Later layers in the array draw BELOW earlier ones.
const SPECS: Record<string, () => ReturnType<typeof lottie>> = {
  offline: () => lottie("offline", 1200, 896, [
    check("saved-1", 800, 330, 46, EMERALD, 40), check("saved-2", 830, 410, 40, EMERALD, 52), check("saved-3", 790, 480, 34, EMERALD, 64),
    pulse("cloud-ring", 672, 175, 230, INDIGO, 0, 50), pulse("cloud-ring-2", 672, 175, 230, INDIGO, 22, 50, 5),
  ]),
  planned: () => lottie("planned", 1200, 896, [
    travel("rider", [[300, 806], [420, 800], [540, 780], [660, 745], [760, 700], [860, 668], [940, 640]], INDIGO, 8, 78),
    pulse("arrive", 943, 625, 120, INDIGO, 80, 30, 7), pulse("start", 265, 790, 110, EMERALD, 2, 30, 7),
  ]),
  capture: () => lottie("capture", 1200, 896, [
    check("captured", 885, 385, 50, EMERALD, 62),
    ...viewfinder("viewfinder", 800, 455, 150, 105, INDIGO, 10),
  ]),
  role: () => lottie("role", 1200, 896, [
    pulse("bubble-1", 318, 232, 170, INDIGO, 4, 36, 6), pulse("bubble-2", 655, 120, 170, INDIGO, 18, 36, 6), pulse("bubble-3", 893, 232, 170, INDIGO, 32, 36, 6),
    pulse("shield", 615, 420, 360, INDIGO, 60, 45, 6),
  ]),
  permissions: () => lottie("permissions", 1200, 896, [
    check("allow-1", 905, 250, 56, EMERALD, 14), check("allow-2", 945, 360, 56, EMERALD, 34), check("allow-3", 905, 470, 56, EMERALD, 54),
  ]),
  desk_glance: () => lottie("desk_glance", 1200, 896, [
    check("glance", 740, 420, 46, EMERALD, 50), pulse("chart", 600, 545, 260, INDIGO, 6, 50, 6),
  ]),
  desk_approve: () => lottie("desk_approve", 1200, 896, [
    check("approve-1", 520, 425, 38, EMERALD, 18), check("approve-2", 595, 418, 38, EMERALD, 32), check("approve-3", 670, 425, 38, EMERALD, 46),
  ]),
  desk_offline: () => lottie("desk_offline", 1200, 896, [
    check("synced", 830, 520, 46, EMERALD, 56), pulse("cloud-ring", 722, 365, 220, INDIGO, 0, 50), pulse("cloud-ring-2", 722, 365, 220, INDIGO, 22, 50, 5),
  ]),
  browser: () => lottie("browser", 1200, 896, [
    check("row-ok", 1005, 310, 42, EMERALD, 46), pulse("search", 780, 135, 200, INDIGO, 6, 45, 6),
  ]),
  role_web: () => lottie("role_web", 896, 1200, [
    pulse("approve", 450, 340, 190, EMERALD, 4, 36, 6), pulse("clients", 722, 366, 190, INDIGO, 20, 36, 6), pulse("reports", 746, 504, 190, AMBER, 36, 36, 6),
  ]),
  phone_web: () => lottie("phone_web", 1200, 896, [
    check("installed", 770, 300, 46, EMERALD, 50), pulse("phone", 682, 370, 200, INDIGO, 6, 45, 6),
  ]),
};

const out = Deno.args[0];
await Deno.mkdir(out, { recursive: true });
for (const [name, build] of Object.entries(SPECS)) {
  ind = 0;
  const json = JSON.stringify(build());
  await Deno.writeTextFile(`${out}/${name}.json`, json);
  console.log(name, json.length, "bytes");
}
