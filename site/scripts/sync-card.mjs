// Copies the card the integration ships into the site, so the demo always
// runs the real one, and collects the MDI symbols it draws and the names it
// gives its layouts.
import { copyFileSync, mkdirSync, readFileSync, readdirSync, writeFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const site = join(dirname(fileURLToPath(import.meta.url)), "..");
const integration = join(site, "..", "custom_components", "annuals");
const out = join(site, "public", "card");
mkdirSync(out, { recursive: true });

const source = readFileSync(join(integration, "frontend", "annuals-card.js"), "utf8");
writeFileSync(join(out, "annuals-card.js"), source);

// The card's own names for its layouts, per language: the demo's buttons
// say what the editor says.
const words = {};
let language = null;
for (const line of source.split("\n")) {
  const block = /^    "?([A-Za-z-]+)"?: \{\s*$/.exec(line);
  if (block) language = block[1];
  if (/^  const LANGUAGE_AUTO/.test(line)) break;
  const word = /^        (layoutStyleList|layoutStyleTimeline|columnsPresetAgenda|columnsPresetMinimal): "((?:[^"\\]|\\.)*)",?\s*$/.exec(line);
  if (language && word) (words[language] ||= {})[word[1]] = JSON.parse(`"${word[2]}"`);
}
// The integration's own words for the event types and a stock exchange's day.
for (const code of Object.keys(words)) {
  const { selector } = JSON.parse(readFileSync(join(integration, "translations", `${code}.json`), "utf8"));
  words[code].types = { ...selector.event_type.options, ...words[code].types };
  words[code].market = selector.market_status.options;
}
writeFileSync(join(site, "src", "demo", "card-words.json"), JSON.stringify(words));
copyFileSync(join(integration, "brand", "icon.png"), join(out, "logo.png"));

// Every symbol the card names.
// The demo household's own symbols come with it.
const household = readFileSync(join(site, "src", "demo", "household.js"), "utf8");
const names = new Set(((source + household).match(/mdi:[a-z0-9-]+/g) || []).map((n) => n.slice(4)));
const icons = {};
for (const name of [...names].sort()) {
  const file = join(site, "node_modules", "@mdi", "svg", "svg", `${name}.svg`);
  if (!existsSync(file)) continue;
  const path = readFileSync(file, "utf8").match(/ d="([^"]+)"/);
  if (path) icons[name] = path[1];
}
writeFileSync(join(site, "src", "demo", "mdi.json"), JSON.stringify(icons));

// The pictures the documentation shows: the repository's own. Animated
// ones are served as they are, the others go through Astro.
const pictures = join(site, "src", "assets", "docs");
const animated = join(site, "public", "docs");
mkdirSync(pictures, { recursive: true });
mkdirSync(animated, { recursive: true });
for (const file of readdirSync(join(site, "..", "docs"))) {
  if (/\.(jpe?g|png|webp|svg)$/i.test(file)) copyFileSync(join(site, "..", "docs", file), join(pictures, file));
  if (/\.gif$/i.test(file)) copyFileSync(join(site, "..", "docs", file), join(animated, file));
}

// The whole set, for the editor's symbol picker. The page fetches it only
// when a picker is opened or a symbol outside the small set is asked for.
const all = {};
const folder = join(site, "node_modules", "@mdi", "svg", "svg");
for (const file of readdirSync(folder).sort()) {
  if (!file.endsWith(".svg")) continue;
  const path = readFileSync(join(folder, file), "utf8").match(/ d="([^"]+)"/);
  if (path) all[file.slice(0, -4)] = path[1];
}
writeFileSync(join(out, "mdi-all.json"), JSON.stringify(all));
console.log(`card copied, ${Object.keys(icons).length} symbols bundled, ${Object.keys(all).length} for the picker`);
