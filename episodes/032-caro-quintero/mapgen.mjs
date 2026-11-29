// usage (run from pipeline dir for node_modules): node mapgen.mjs <outdir>
import fs from "fs"; import path from "path"; import { createRequire } from "module";
import * as d3 from "d3-geo"; import * as topo from "topojson-client";
const require = createRequire(import.meta.url); const { chromium } = require("playwright");
const NM = path.resolve("node_modules"); const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const world = JSON.parse(fs.readFileSync(`${NM}/world-atlas/countries-50m.json`));
const countries = topo.feature(world, world.objects.countries);
const states = JSON.parse(fs.readFileSync(`${NM}/us-atlas/states-10m.json`)); const us = topo.feature(states, states.objects.states);
const W = 2560, H = 1440;
const MAPS = {
  mexico: { box: [[-119, 14], [-96, 34]], cities: { guad: [-103.35, 20.67, "GUADALAJARA"], badi: [-107.55, 25.37, "BADIRAGUATO"], chih: [-106.1, 28.6, "CHIHUAHUA (STATE)"], choix: [-108.32, 26.71, "CHOIX"], mexicali: [-115.47, 32.66, "MEXICALI / CALEXICO"], fresno: [-119.79, 36.74, "FRESNO"] } },
  americas: { box: [[-122, 7], [-70, 43]], cities: { guad: [-103.35, 20.67, "GUADALAJARA"], cr: [-84.08, 9.93, "COSTA RICA"], bk: [-73.99, 40.69, "BROOKLYN"], badi: [-107.55, 25.37, "SINALOA"] } },
  career: { box: [[-123, 18], [-98, 38]], cities: { mexicali: [-115.47, 32.66, "CALEXICO"], fresno: [-119.79, 36.74, "FRESNO"], guad: [-103.35, 20.67, "GUADALAJARA"] } },
};
const browser = await chromium.launch(); const meta = {};
for (const [name, m] of Object.entries(MAPS)) {
  const pad = 0;
  const ext = { type: "MultiPoint", coordinates: [m.box[0], m.box[1], [m.box[0][0], m.box[1][1]], [m.box[1][0], m.box[0][1]]] };
  const proj = d3.geoMercator().fitExtent([[60, 60], [W - 60, H - 60]], ext); const path_ = d3.geoPath(proj);
  const land = countries.features.map(f => `<path d="${path_(f)}" fill="#1c2128" stroke="#3b4350" stroke-width="2"/>`).join("");
  const st = us.features.map(f => `<path d="${path_(f)}" fill="none" stroke="#2a313b" stroke-width="1.5"/>`).join("");
  const grid = d3.geoGraticule().step([5, 5])(); const gr = `<path d="${path_(grid)}" fill="none" stroke="#202833" stroke-width="1"/>`;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><rect width="${W}" height="${H}" fill="#0b1118"/>${gr}${land}${st}</svg>`;
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.setContent(`<body style="margin:0">${svg}</body>`); await page.screenshot({ path: `${out}/map_${name}.png` }); await page.close();
  meta[name] = { w: W, h: H, cities: Object.fromEntries(Object.entries(m.cities).map(([k, c]) => { const p = proj([c[0], c[1]]); return [k, { x: p[0], y: p[1], label: c[2] }]; })) };
}
await browser.close(); fs.writeFileSync(`${out}/maps.json`, JSON.stringify(meta, null, 1)); console.log("maps ok");
