// CASE FILE 038 graphics: every scene = ~1.2 s of animated intro frames (1080p) + ONE hi-res (3840x2160) still that the
// assembler pushes/pans with an eased camera (so nothing is ever frozen). usage: node gfx_b.mjs spec.json outdir  (run from pipeline/)
import fs from "fs";
import path from "path";
import { createRequire } from "module";
import * as d3 from "d3-geo";
import * as topo from "topojson-client";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const NM = path.resolve("node_modules");
const states = JSON.parse(fs.readFileSync(`${NM}/us-atlas/states-10m.json`));
const countiesTopo = JSON.parse(fs.readFileSync(`${NM}/us-atlas/counties-10m.json`));
const usStates = topo.feature(states, states.objects.states).features;
const usCounties = topo.feature(countiesTopo, countiesTopo.objects.counties).features;
const W = 1920, H = 1080;
const FONTS = `
@font-face{font-family:Anton;src:url(file://${NM}/@fontsource/anton/files/anton-latin-400-normal.woff2)}
@font-face{font-family:Oswald;font-weight:500;src:url(file://${NM}/@fontsource/oswald/files/oswald-latin-500-normal.woff2)}
@font-face{font-family:Oswald;font-weight:700;src:url(file://${NM}/@fontsource/oswald/files/oswald-latin-700-normal.woff2)}
@font-face{font-family:Plex;font-weight:500;src:url(file://${NM}/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2)}
@font-face{font-family:Plex;font-weight:600;src:url(file://${NM}/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2)}`;
const CSS = `${FONTS}
:root{--ink:#0a0d12;--bone:#EEE9DD;--red:#E4572E;--amber:#F2B134;--steel:#8d98a8;--paper:#e6e1d3}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden;background:var(--ink);color:var(--bone)}
.stage{position:absolute;inset:0;background:radial-gradient(ellipse at 24% 70%,#3a2417 0%,#120b08 70%),linear-gradient(115deg,#0d1118 0 55%,#1a1210 100%)}
.mono{font-family:Plex;font-weight:600;letter-spacing:.2em;color:var(--steel);text-transform:uppercase}
.anton{font-family:Anton;letter-spacing:.01em}
.osw{font-family:Oswald;font-weight:700;letter-spacing:.05em;text-transform:uppercase}
.a{will-change:transform,opacity}
.src{position:absolute;right:70px;top:58px;max-width:1000px;text-align:right;font-family:Plex;font-weight:600;font-size:21px;letter-spacing:.12em;color:#a7adb6;text-transform:uppercase}
.kick{position:absolute;left:70px;top:52px;font-family:Plex;font-weight:600;font-size:24px;letter-spacing:.3em;color:var(--red);text-transform:uppercase}
`;
const ANIM = `<script>
const cl=x=>Math.max(0,Math.min(1,x)), ez=x=>1-Math.pow(1-x,3);
window.setT=function(t){document.querySelectorAll('[data-d]').forEach(el=>{
 const d=parseFloat(el.dataset.d),dur=parseFloat(el.dataset.dur||'0.45'),k=el.dataset.k||'fade',p=ez(cl((t-d)/dur));
 if(k==='fade'){el.style.opacity=p;el.style.transform=(el.dataset.base||'')+' translateY('+(26*(1-p))+'px)'}
 else if(k==='pop'){el.style.opacity=p;el.style.transform=(el.dataset.base||'')+' scale('+(1.3-0.3*p)+')'}
 else if(k==='slam'){el.style.opacity=p>0?1:0;el.style.transform=(el.dataset.base||'')+' scale('+(1.7-0.7*p)+') rotate('+(-8*(1-p))+'deg)'}
 else if(k==='draw'){const L=el.getTotalLength();el.style.strokeDasharray=L;el.style.strokeDashoffset=L*(1-p);el.style.opacity=p>0?1:0}
 else if(k==='wipe'){el.style.clipPath='inset(0 '+(100-100*p)+'% 0 0)'}
 else if(k==='grow'){el.style.transformOrigin='left center';el.style.transform='scaleX('+p+')'}
 else if(k==='count'){const to=parseFloat(el.dataset.to);el.textContent=(el.dataset.pre||'')+Math.round(to*p).toLocaleString('en-US')+(el.dataset.suf||'')}
});};
</script>`;
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;");
const page = (body, extra = "") => `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}${extra}</style></head><body><div class="stage"></div>${body}${ANIM}</body></html>`;
const src = (s) => (s ? `<div class="src a" data-d="0.3">${esc(s)}</div>` : "");
const kick = (s) => (s ? `<div class="kick a" data-d="0">${esc(s)}</div>` : "");

// ---------- paper document (designed summary, always labelled) ----------
function docHtml(o) {
  const lines = o.lines.map((l, i) => {
    const hl = o.hl === i;
    return `<div class="a" data-d="${0.35 + i * 0.12}" style="font-family:Plex;font-weight:500;font-size:${o.fs || 30}px;line-height:1.45;color:#1b1b1d;margin:7px 0;padding:2px 10px;${hl ? "background:linear-gradient(transparent 8%,#ffd84a 8%,#ffd84a 92%,transparent 92%);" : ""}">${esc(l)}</div>`;
  }).join("");
  return page(`${kick(o.kicker)}
  <div class="a" data-d="0.05" data-dur="0.7" style="position:absolute;left:${o.left ?? 330}px;top:${o.top ?? 140}px;width:${o.w ?? 1260}px;min-height:${o.h ?? 600}px;background:var(--paper);box-shadow:0 30px 80px #000c, 0 0 0 1px #0004;padding:56px 70px;transform:rotate(${o.rot ?? -0.6}deg)">
    <div style="font-family:Plex;font-weight:600;font-size:22px;letter-spacing:.22em;color:#5b5a55;text-transform:uppercase;border-bottom:3px solid #1b1b1d;padding-bottom:14px;margin-bottom:22px">${esc(o.header)}</div>
    <div style="font-family:Oswald;font-weight:700;font-size:${o.tfs || 52}px;line-height:1.08;color:#111;text-transform:uppercase;margin:12px 0 22px">${esc(o.title)}</div>
    ${lines}
    ${o.stamp ? `<div class="a" data-k="slam" data-d="1.0" data-base="rotate(-9deg)" style="position:absolute;right:60px;bottom:50px;border:9px solid #b8431f;color:#b8431f;font-family:Plex;font-weight:600;font-size:46px;letter-spacing:.18em;padding:8px 26px;text-transform:uppercase;transform:rotate(-9deg)">${esc(o.stamp)}</div>` : ""}
  </div>
  ${src(o.source)}`);
}

// ---------- California map ----------
function mapHtml(o) {
  const ca = usCounties.filter((f) => String(f.id).startsWith("06"));
  const proj = d3.geoConicConformal().parallels([34, 40.5]).rotate([120, 0]);
  const box = { type: "FeatureCollection", features: o.boxCounties ? ca.filter((f) => o.boxCounties.includes(String(f.id))) : ca };
  proj.fitExtent([[o.mx ?? 560, o.my ?? 150], [W - (o.mx ?? 560), H - 120]], box);
  const path = d3.geoPath(proj);
  const hiC = new Set((o.hiCounties || []).map(String));
  const counties = ca.map((f) => `<path d="${path(f)}" fill="${hiC.has(String(f.id)) ? "#6a2a14" : "#161c25"}" stroke="#2c3542" stroke-width="1"/>`).join("");
  const outline = usStates.filter((f) => String(f.id) === "06").map((f) => `<path d="${path(f)}" fill="none" stroke="#8d98a8" stroke-width="3"/>`).join("");
  const other = usStates.filter((f) => String(f.id) !== "06").map((f) => `<path d="${path(f)}" fill="#0e1218" stroke="#222a35" stroke-width="1.5"/>`).join("");
  const pts = (o.cities || []).map((c, i) => {
    const [x, y] = proj([c.lon, c.lat]);
    const col = c.c || "#E4572E";
    const right = c.side !== "left";
    const lx = right ? x + (c.dx ?? 150) : x - (c.dx ?? 150);
    return `<g class="a" data-k="pop" data-d="${0.35 + i * 0.28}" data-dur="0.4" style="transform-origin:${x}px ${y}px">
      <path d="M${x},${y} L${lx + (right ? -14 : 14)},${y + (c.dy || 0)}" stroke="${col}" stroke-width="3" opacity=".7"/>
      <circle cx="${x}" cy="${y}" r="${c.r || 11}" fill="${col}"/><circle cx="${x}" cy="${y}" r="${(c.r || 11) + 9}" fill="none" stroke="${col}" stroke-width="3" opacity=".6"/>
      <text x="${lx}" y="${y + 9 + (c.dy || 0)}" text-anchor="${right ? "start" : "end"}" font-family="Oswald" font-weight="700" font-size="${c.fs || 38}" fill="#EEE9DD" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="1">${esc(c.name)}</text>
      ${c.sub ? `<text x="${lx}" y="${y + 42 + (c.dy || 0)}" text-anchor="${right ? "start" : "end"}" font-family="Plex" font-weight="600" font-size="22" fill="#F2B134" stroke="#000" stroke-width="5" paint-order="stroke" letter-spacing="2">${esc(c.sub)}</text>` : ""}
    </g>`;
  }).join("");
  return page(`<svg width="${W}" height="${H}" style="position:absolute;inset:0">${other}${counties}${outline}${pts}</svg>
   ${kick(o.kicker)}${o.title ? `<div class="anton a" data-d="0.1" style="position:absolute;left:70px;top:96px;font-size:62px;line-height:1">${esc(o.title)}</div>` : ""}${src(o.source)}`);
}

// ---------- timeline (vertical-time horizontal rail) ----------
function timelineHtml(o) {
  const n = o.events.length, x0 = 260, x1 = W - 260;
  const ev = o.events.map((e, i) => {
    const x = x0 + (n === 1 ? 0.5 : i / (n - 1)) * (x1 - x0), up = i % 2 === 0;
    const last = e.hot;
    return `<div class="a" data-d="${0.3 + i * 0.3}" style="position:absolute;left:${x - 12}px;top:${H / 2 - 12}px;width:24px;height:24px;border-radius:50%;background:${last ? "#E4572E" : "#ECE7DC"};box-shadow:0 0 0 8px #0b0b0d"></div>
    <div class="a" data-d="${0.35 + i * 0.3}" style="position:absolute;left:${x - 150}px;width:300px;text-align:center;${up ? `bottom:${H / 2 + 50}px` : `top:${H / 2 + 50}px`}">
      <div class="anton" style="font-size:54px;color:${last ? "#FF7A4D" : "#ECE7DC"};line-height:1">${esc(e.y)}</div>
      <div style="font-family:Oswald;font-weight:500;font-size:29px;line-height:1.15;margin-top:8px;color:#d6d1c4">${esc(e.t)}</div></div>`;
  }).join("");
  return page(`${kick(o.kicker)}<div class="anton a" data-d="0.05" style="position:absolute;left:70px;top:96px;font-size:64px">${esc(o.title)}</div>
   <div class="a" data-k="grow" data-d="0.1" data-dur="1.1" style="position:absolute;left:${x0}px;width:${x1 - x0}px;top:${H / 2 - 3}px;height:6px;background:#8a919b"></div>${ev}${src(o.source)}`);
}

// ---------- big number over a slowly drifting map texture ----------
function numHtml(o) {
  return page(`${kick(o.kicker)}
   <div class="a" data-d="0.1" style="position:absolute;left:0;right:0;top:${o.top ?? 250}px;text-align:center">
     <div class="anton" style="font-size:${o.fs || 330}px;line-height:1;color:${o.color || "#ECE7DC"};text-shadow:0 8px 0 #000a">${o.to ? `<span class="a" data-k="count" data-d="0.15" data-dur="0.9" data-to="${o.to}" data-pre="${o.pre || ''}" data-suf="${o.suf || ''}">0</span>` : `<span class="a" data-k="slam" data-d="0.1" data-base="">${esc(o.text || "")}</span>`}</div>
     <div class="osw a" data-d="0.9" style="font-size:54px;color:#F2B134;margin-top:14px;letter-spacing:.08em">${esc(o.sub)}</div>
     ${o.sub2 ? `<div class="a" data-d="1.1" style="font-family:Oswald;font-weight:500;font-size:36px;color:#b9b4a8;margin-top:18px">${esc(o.sub2)}</div>` : ""}</div>${src(o.source)}`);
}

// ---------- org chart: the General Council as the charging documents describe it ----------
function orgHtml(o) {
  const box = (x, y, w, h, h1, h2, h3, col, d, bg) => `<div class="a" data-d="${d}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:4px solid ${col};background:${bg || "#10151c"};padding:16px 20px;text-align:center">
     <div class="mono" style="font-size:19px;color:${col}">${esc(h1)}</div><div class="anton" style="font-size:46px;line-height:1.08;margin-top:8px">${esc(h2)}</div><div style="font-family:Oswald;font-weight:500;font-size:25px;color:#c9c9c0;margin-top:6px">${esc(h3)}</div></div>`;
  const ln = (x1, y1, x2, y2, d) => `<div class="a" data-k="grow" data-d="${d}" style="position:absolute;left:${x1}px;top:${y1}px;width:${x2 - x1}px;height:${y2 - y1}px;background:#8d98a8"></div>`;
  return page(`${kick(o.kicker)}
   <div class="anton a" data-d="0.05" style="position:absolute;left:0;right:0;top:92px;text-align:center;font-size:76px">THE GENERAL COUNCIL</div>
   ${ln(958, 190, 962, 250, 0.4)}${ln(240, 250, 1680, 254, 0.5)}${ln(238, 250, 242, 290, 0.6)}${ln(958, 250, 962, 290, 0.6)}${ln(1678, 250, 1682, 290, 0.6)}
   ${box(40, 290, 400, 230, "GENERAL", "STREETS", "oversees the streets", "#8d98a8", 0.7)}
   ${box(760, 290, 400, 230, "GENERAL", "PRISONS", "James Perez, per the jury", "#8d98a8", 0.85)}
   ${box(1480, 290, 400, 230, "GENERAL", "ADVOCATES OFFICE", "David Cervantes, per prosecutors", "#E4572E", 1.0, "#2a1710")}
   ${ln(958, 520, 962, 580, 1.3)}
   ${box(440, 580, 1040, 150, "INNER COUNCIL · FOUR MEN", "ADVISE THE GENERALS, ACT AS A CHECK", "George Franco and Guillermo Solorio among them", "#F2B134", 1.4)}
   <div class="a" data-d="1.9" style="position:absolute;left:70px;right:70px;top:770px;font-family:Oswald;font-weight:500;font-size:30px;color:#d6d1c4;text-align:center;line-height:1.3">${esc(o.note || "")}</div>${src(o.source)}`);
}

// ---------- counts rack: 8 counts stamped GUILTY ----------
function countsHtml(o) {
  const rows = o.rows.map((r, i) => `<div class="a" data-d="${0.3 + i * 0.22}" style="display:flex;align-items:center;gap:28px;height:76px;border-bottom:2px solid #2a2b31">
    <div class="anton" style="font-size:46px;width:170px;color:#F2B134">${esc(r.n)}</div>
    <div style="font-family:Oswald;font-weight:500;font-size:34px;flex:1;line-height:1.1">${esc(r.t)}</div>
    <div class="a" data-k="slam" data-d="${0.75 + i * 0.22}" data-base="" style="border:6px solid #E4572E;color:#FF7A4D;font-family:Plex;font-weight:600;font-size:30px;letter-spacing:.2em;padding:4px 16px">GUILTY</div></div>`).join("");
  return page(`${kick(o.kicker)}<div class="anton a" data-d="0.05" style="position:absolute;left:70px;top:92px;font-size:68px">${esc(o.title)}</div>
   <div style="position:absolute;left:150px;right:150px;top:200px">${rows}</div>${src(o.source)}`);
}

// ---------- sentence bars ----------
function barsHtml(o) {
  const mx = Math.max(...o.rows.map((r) => r.v));
  const rows = o.rows.map((r, i) => `<div style="margin-bottom:30px"><div style="display:flex;justify-content:space-between;font-family:Oswald;font-weight:700;font-size:44px;letter-spacing:.04em;text-transform:uppercase" class="a" data-d="${0.2 + i * 0.3}"><span>${esc(r.name)}</span><span style="color:${r.c}">${esc(r.label)}</span></div>
    <div class="a" data-k="grow" data-d="${0.35 + i * 0.3}" data-dur="1.0" style="height:48px;width:${(r.v / mx) * 100}%;background:${r.c};margin-top:8px"></div>
    <div class="a" data-d="${0.5 + i * 0.3}" style="font-family:Plex;font-weight:600;font-size:22px;letter-spacing:.14em;color:#a7adb6;margin-top:8px">${esc(r.sub)}</div></div>`).join("");
  return page(`${kick(o.kicker)}<div class="anton a" data-d="0.05" style="position:absolute;left:70px;top:92px;font-size:68px">${esc(o.title)}</div>
   <div style="position:absolute;left:150px;right:150px;top:230px">${rows}</div>${src(o.source)}`);
}

// ---------- quote (opinion/news) ----------
function quoteHtml(o) {
  const L = !!o.light;
  return page(`${L ? '<div style="position:absolute;inset:0;background:#e9e2d0"></div>' : ""}${kick(o.kicker)}
   <div class="a" data-d="0.15" style="position:absolute;left:${o.left ?? 210}px;right:${o.right ?? 210}px;top:${o.top ?? 270}px">
    <div class="anton" style="font-size:${o.fs || 86}px;line-height:1.12;color:${L ? "#15151a" : "#ECE7DC"}"><span style="color:#E4572E">&ldquo;</span>${esc(o.q)}<span style="color:#E4572E">&rdquo;</span></div>
    <div class="osw" style="font-size:40px;color:${L ? "#7a4a08" : "#F2B134"};margin-top:34px">${esc(o.who)}</div></div>${L ? '<style>.src{color:#444!important}</style>' : ""}${src(o.source)}`);
}

function chapterHtml(o) {
  const V = { I: ["", "left:150px;top:110px", "color:#E4572E", "left:150px;right:150px;top:560px", ""],
    II: ["background:linear-gradient(90deg,#E4572E 0 38%,#0b0b0d 38%)", "left:70px;top:170px", "color:#0b0b0d", "left:820px;right:100px;top:380px", ""],
    III: ["background:#e9e2d0", "right:120px;top:90px", "color:#E4572E", "left:130px;right:130px;top:690px", "color:#15151a"],
    IV: ["background:linear-gradient(180deg,#E4572E 0 40%,#0b0b0d 40%)", "right:120px;top:480px", "color:#ECE7DC", "left:110px;right:110px;top:110px", "color:#0b0b0d"],
    V: ["background:radial-gradient(ellipse at 50% 45%,#5a3a12 0%,#0b0b0d 70%)", "left:0;right:0;top:60px;text-align:center", "color:#F2B134", "left:0;right:0;top:640px;text-align:center", ""],
    VI: ["background:linear-gradient(180deg,#e9e2d0 0 55%,#0b0b0d 55%)", "left:150px;top:90px", "color:#E4572E", "left:150px;right:150px;top:640px", ""] }[o.n] || ["", "left:150px;top:110px", "color:#E4572E", "left:150px;right:150px;top:560px", ""];
  const dark = V[4] ? V[4] : "";
  return page(`<div style="position:absolute;inset:0;${V[0]}"></div><div class="a" data-d="0.05" style="position:absolute;${V[1]}"><div class="anton" style="font-size:430px;line-height:.9;${V[2]}">${esc(o.n)}</div></div>
   <div class="a" data-d="0.35" style="position:absolute;${V[3]}"><div class="mono" style="font-size:26px;color:${o.n === "III" || o.n === "IV" ? "#555" : "#8a919b"}">CASE FILE 038 · CHAPTER ${esc(o.n)}</div><div class="anton" style="font-size:120px;line-height:1.05;margin-top:12px;${dark}">${esc(o.t)}</div></div>${src(o.source)}`);
}
function titleHtml(o) {
  return page(`<div class="a" data-d="0.1" style="position:absolute;left:150px;right:150px;top:220px"><div class="mono" style="font-size:30px;color:#E4572E">COLD WARRANT · CASE FILE 038</div>
   <div class="anton" style="font-size:132px;line-height:1.04;margin-top:26px">${esc(o.title)}</div>
   <div class="osw" style="font-size:44px;color:#F2B134;margin-top:30px">${esc(o.sub)}</div></div>`);
}
const T = { chapter: chapterHtml, title: titleHtml, doc: docHtml, map: mapHtml, timeline: timelineHtml, num: numHtml, org: orgHtml, counts: countsHtml, bars: barsHtml, quote: quoteHtml };
const [specPath, outDir] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specPath));
fs.mkdirSync(outDir, { recursive: true });
const browser = await chromium.launch();
const ctx1 = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
const ctx2 = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
for (const s of spec) {
  const dir = path.join(outDir, s.key);
  if (fs.existsSync(path.join(dir, "hi.jpg"))) continue;
  fs.mkdirSync(dir, { recursive: true });
  const html = T[s.type](s);
  fs.writeFileSync(`${dir}/p.html`, html); const p1 = await ctx1.newPage(); await p1.goto('file://' + path.resolve(dir, 'p.html')); await p1.evaluate(() => document.fonts.ready);
  const NF = 36;
  for (let i = 0; i < NF; i++) { await p1.evaluate((t) => window.setT(t), (i / 30)); await p1.screenshot({ path: `${dir}/i${String(i + 1).padStart(4, "0")}.jpg`, type: "jpeg", quality: 90 }); }
  await p1.close();
  const p2 = await ctx2.newPage(); await p2.goto('file://' + path.resolve(dir, 'p.html')); await p2.evaluate(() => document.fonts.ready);
  await p2.evaluate(() => window.setT(99)); await p2.screenshot({ path: `${dir}/hi.jpg`, type: "jpeg", quality: 93 }); await p2.close();
  console.log("ok", s.key, flush());
}
function flush() { return ""; }
await browser.close();
console.log("gfx done");
