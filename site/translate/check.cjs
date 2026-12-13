// Every language against English: the same keys, the same pages, and what
// must not change did not.
const fs = require("fs"), path = require("path");
const R = path.join(__dirname, "..", "src") + "/";
const en = JSON.parse(fs.readFileSync(R + "i18n/en.json", "utf8"));
const shape = (o) => Array.isArray(o) ? "[" + o.map(shape).join(",") + "]" : o && typeof o === "object" ? "{" + Object.keys(o).map((k) => k + ":" + shape(o[k])).join(",") + "}" : "s";
const flat = (o, p = "", out = {}) => { for (const k in o) { const v = o[k]; if (v && typeof v === "object") flat(v, p + k + ".", out); else out[p + k] = v; } return out; };
const enFlat = flat(en);
const pages = fs.readdirSync(R + "content/docs/en").sort();
const strip = (s) => s.replace(/\r/g, "");
const facts = (md) => ({
  code: (md.match(/```[\s\S]*?```/g) || []).map((b) => b.replace(/alias: ".*"/g, "alias").replace(/(^| )#.*$/gm, "#")).join("\n"),
  inline: (md.match(/`[^`\n]+`/g) || []).sort().join("|"),
  targets: [...md.matchAll(/\]\(([^)#\s]*)(#[^)\s]*)?\)/g)].map((m) => m[1]).sort().join("|"),
  images: [...md.matchAll(/!\[[^\]]*\]\(([^)]+)\)/g)].map((m) => m[1]).sort().join("|"),
  heads: (md.match(/^#{2,4} /gm) || []).join(""),
  rows: (md.match(/^\|/gm) || []).length,
  bullets: (md.match(/^(- |\d+\. )/gm) || []).length,
});
const langs = process.argv.slice(2);
let bad = 0;
(async () => {
const { default: Slugger } = await import("github-slugger");
const headings = (md) => { const g = new Slugger(); return new Set([...md.replace(/```[\s\S]*?```/g, "").matchAll(/^#{1,6} (.+)$/gm)].map((m) => g.slug(m[1].replace(/[`*]/g, "").replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")))); };
for (const code of langs) {
  const issues = [];
  let j;
  try { j = JSON.parse(fs.readFileSync(R + `i18n/${code}.json`, "utf8")); } catch (e) { issues.push("json: " + e.message); }
  if (j) {
    if (shape(j) !== shape(en)) issues.push("json shape differs");
    const f = flat(j);
    for (const k in enFlat) {
      const a = String(enFlat[k]), b = String(f[k] ?? "");
      const ph = (t) => (t.match(/\{\w+\}/g) || []).sort().join();
      if (ph(a) !== ph(b)) issues.push("placeholder " + k);
      if (!b.trim()) issues.push("empty " + k);
      if (code !== "en" && a === b && a.length > 13 && !/coffee|meta\.title/.test(k)) issues.push("untranslated " + k);
    }
    if (f["foot.coffee"] !== "Buy me a ☕/🍺") issues.push("foot.coffee changed");
  }
  const dir = R + `content/docs/${code}`;
  const have = fs.existsSync(dir) ? fs.readdirSync(dir).sort() : [];
  if (have.join() !== pages.join()) issues.push("pages: " + have.length + "/" + pages.length);
  for (const page of pages) {
    if (!have.includes(page)) continue;
    const a = strip(fs.readFileSync(R + `content/docs/en/${page}`, "utf8")), b = strip(fs.readFileSync(`${dir}/${page}`, "utf8"));
    if (!/^---\ntitle: ".+"\ndescription: ".+"\n---\n/.test(b)) issues.push(page + ": front matter");
    const fa = facts(a), fb = facts(b);
    for (const k of Object.keys(fa)) if (fa[k] !== fb[k]) issues.push(`${page}: ${k}` + (typeof fa[k] === "number" ? ` ${fb[k]}/${fa[k]}` : ""));
    for (const m of b.matchAll(/\]\(([^)#\s]*)#([^)\s]+)\)/g)) {
      if (/^https?:/.test(m[1]) || m[2] === "playground") continue;
      const name = m[1] ? m[1].replace(/^\.\.\//, "").replace(/\/$/, "") || "overview" : page.slice(0, -3);
      const file = `${dir}/${name}.md`;
      if (fs.existsSync(file) && !headings(strip(fs.readFileSync(file, "utf8"))).has(decodeURIComponent(m[2]))) issues.push(`${page}: no heading for ${m[0].slice(2)}`);
    }
    if (code !== "en" && a === b) issues.push(page + ": identical to English");
  }
  bad += issues.length;
  console.log(code, issues.length ? "\n  " + issues.join("\n  ") : "ok");
}
console.log("issues:", bad);
})();
