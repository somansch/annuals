// Writes glossary/<code>.tsv for the translators: every text of the
// integration and its card, English beside the language's own.
const fs = require("fs"), path = require("path");
const site = path.join(__dirname, ".."), integration = path.join(site, "..", "custom_components", "annuals");
const source = fs.readFileSync(path.join(integration, "frontend", "annuals-card.js"), "utf8").replace(/\r\n/g, "\n");
const start = source.indexOf("  const STRINGS = {");
const end = source.indexOf("\n  };\n", start);
const CARD = new Function(source.slice(start, end + 5) + "\nreturn STRINGS;")();
const flat = (o, p = "", out = {}) => {
  for (const k in o) {
    const v = o[k];
    if (v && typeof v === "object") flat(v, p + k + ".", out);
    else if (typeof v === "string") out[p + k] = v.replace(/[\t\n]+/g, " ");
  }
  return out;
};
const backend = (code) => flat(JSON.parse(fs.readFileSync(path.join(integration, "translations", `${code}.json`), "utf8")));
const en = { card: flat(CARD.en), integration: backend("en") };
fs.mkdirSync(path.join(__dirname, "glossary"), { recursive: true });
for (const code of Object.keys(CARD)) {
  if (code === "en") continue;
  const own = { card: flat(CARD[code]), integration: backend(code) };
  const seen = new Set(), rows = [];
  for (const side of ["card", "integration"])
    for (const [k, v] of Object.entries(en[side])) {
      const row = `${v}\t${own[side][k] ?? "?"}`;
      if (!seen.has(row)) rows.push(`${side}\t${row}`);
      seen.add(row);
    }
  // Short texts first: those are the labels.
  rows.sort((a, b) => a.split("\t")[1].length - b.split("\t")[1].length);
  fs.writeFileSync(path.join(__dirname, "glossary", `${code}.tsv`), rows.join("\n") + "\n");
  console.log(code, rows.length);
}
