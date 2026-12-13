// Wires the page to the card: the card's own editor writes its settings,
// the household tab writes what the made-up household holds, the card
// redraws, and the YAML shows what the dashboard would store.
import { defineElements, createBackend, setIconsUrl } from "./hass.js";
import { buildHousehold, HOUSEHOLD_DEFAULTS, TODO_LIST, CALENDAR } from "./household.js";
import WORDS from "./card-words.json";

const TAG = "annuals-card";
const TYPE = `custom:${TAG}`;
const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

// The page's words for this language, and the language Home Assistant
// speaks - the page's own to begin with.
const TEXT = JSON.parse($("#i18n").textContent);
let haLanguage = document.documentElement.lang || "en";

// A reading to start from: the card's settings for it, and the card's own
// name for it. The list and the timeline carry the household's to-do
// list, the agenda its family calendar too.
const PRESETS = {
  list: [{ todo_lists: [TODO_LIST] }, "layoutStyleList"],
  agenda: [
    {
      columns: [
        { id: "date_block", type: "date_block" },
        { id: "accent_bar", type: "accent_bar" },
        { id: "full_name_type", type: "full_name_type" },
        { id: "badge", type: "badge" },
        { id: "icon", type: "icon" },
      ],
      week_separators: true,
      week_separator_label: true,
      calendar_nav: true,
      show_search: true,
      external_calendars: [CALENDAR],
      todo_lists: [TODO_LIST],
    },
    "columnsPresetAgenda",
  ],
  minimal: [
    {
      columns: [
        { id: "name", type: "name" },
        { id: "badge", type: "badge" },
        { id: "when", type: "when" },
      ],
      count: 5,
    },
    "columnsPresetMinimal",
  ],
  timeline: [{ layout_style: "timeline", todo_lists: [TODO_LIST] }, "layoutStyleTimeline"],
};

const settings = { ...HOUSEHOLD_DEFAULTS };
// The to-do items ticked off on the card.
const done = new Set();
let household = buildHousehold(settings, done, haLanguage);
// As the editor hands it over: changes only.
let config = { type: TYPE };
let preset = "list";
let card = null;
let editor = null;

const backend = createBackend({
  source: () => household,
  onTodoDone: (uid) => {
    done.add(uid);
    refresh();
  },
});

function refresh() {
  household = buildHousehold(settings, done, haLanguage);
  if (card) card.hass = backend.hass();
  if (editor) editor.hass = backend.hass();
}

// ------------------------------------------------------------ the settings

function applyConfig(next, fromEditor) {
  config = { type: TYPE, ...next };
  if (card) card.setConfig(config);
  // Home Assistant hands every change back to the editor; so does the page.
  if (editor && !fromEditor) editor.setConfig(config);
  $("#yaml").textContent = toYaml(config);
}

function yamlValue(value, indent) {
  if (Array.isArray(value)) {
    if (!value.length) return " []";
    return value
      .map((item) =>
        item && typeof item === "object"
          ? `\n${indent}-${yamlValue(item, `${indent}  `).replace(/^\n\s*/, " ")}`
          : `\n${indent}- ${yamlScalar(item)}`,
      )
      .join("");
  }
  if (value && typeof value === "object") {
    return Object.entries(value)
      .map(([key, item]) => `\n${indent}${key}:${yamlValue(item, `${indent}  `)}`)
      .join("");
  }
  return ` ${yamlScalar(value)}`;
}

function yamlScalar(value) {
  if (typeof value !== "string") return String(value);
  const plain = /^[A-Za-z_/][\w ./:-]*$/.test(value) && !/^(true|false|null|yes|no|on|off)$/i.test(value) && !/: |\s$/.test(value);
  return plain ? value : JSON.stringify(value);
}

function toYaml(value) {
  return Object.entries(value)
    .filter(([, item]) => item !== undefined)
    .map(([key, item]) => `${key}:${yamlValue(item, "  ")}`)
    .join("\n");
}

// ------------------------------------------------------------ the editor

async function mountEditor() {
  const mount = $("[data-editor]");
  const Card = customElements.get(TAG);
  if (!mount || !Card.getConfigElement) return;
  // An editor writes its words once, when it is built - in Home Assistant
  // it is built anew every time the dialog opens. A new language builds a
  // new one here, open where the old one was.
  const before = editor;
  const next = await Card.getConfigElement();
  if (before) {
    next._openSuper = before._openSuper;
    next._activeSuper = before._activeSuper;
    next._activeGroup = before._activeGroup;
  }
  next.hass = backend.hass();
  next.setConfig(config);
  next.addEventListener("config-changed", (event) => {
    event.stopPropagation();
    applyConfig(event.detail.config, true);
    next.setConfig(config);
  });
  editor = next;
  mount.replaceChildren(editor);
}

// The readings by the names the card gives them in Home Assistant's language.
function namePresets() {
  const words = WORDS[haLanguage] || WORDS.en;
  for (const label of $$("[data-preset-name]")) {
    const key = PRESETS[label.dataset.presetName][1];
    label.textContent = words[key] || WORDS.en[key];
  }
}

// ------------------------------------------------------------ the household

function syncHousehold() {
  for (const input of $$("[data-household]")) {
    const key = input.dataset.household;
    if (input.type === "radio") input.checked = input.value === String(settings[key]);
    else input.checked = settings[key] === true;
  }
  $("#scenario-hint").textContent = (TEXT.hints[settings.scenario] || "").replace("{name}", buildHousehold(settings, done, haLanguage).star);
}

// ------------------------------------------------------------ the page

async function start() {
  backend.setLanguage(haLanguage);
  const base = document.documentElement.dataset.base;
  setIconsUrl(`${base}card/mdi-all.json`);
  defineElements();
  await import(/* @vite-ignore */ `${base}card/annuals-card.js`);
  await customElements.whenDefined(TAG);

  card = document.createElement(TAG);
  card.setConfig(config);
  card.hass = backend.hass();
  $("[data-card]").replaceChildren(card);
  await mountEditor();
  namePresets();

  document.addEventListener("input", (event) => {
    const input = event.target;
    if (!input.dataset) return;
    if ("preset" in input.dataset) {
      if (input.checked) {
        preset = input.value;
        applyConfig(PRESETS[preset][0]);
      }
      return;
    }
    if (!input.dataset.household) return;
    if (input.type === "radio" && !input.checked) return;
    const key = input.dataset.household;
    settings[key] = input.type === "checkbox" ? input.checked : input.value;
    syncHousehold();
    refresh();
  });

  document.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    if (button.dataset.tab) {
      $$("[data-tab]").forEach((item) => item.setAttribute("aria-selected", String(item === button)));
      $$("[data-panel]").forEach((panel) => (panel.hidden = panel.dataset.panel !== button.dataset.tab));
    } else if (button.id === "reset") {
      done.clear();
      refresh();
      applyConfig(PRESETS[preset][0]);
    } else if (button.id === "copy") {
      const done = () => {
        button.textContent = TEXT.copied;
        setTimeout(() => (button.textContent = TEXT.copy), 1600);
      };
      navigator.clipboard.writeText($("#yaml").textContent).then(done, () => {
        const range = document.createRange();
        range.selectNodeContents($("#yaml"));
        getSelection().removeAllRanges();
        getSelection().addRange(range);
      });
    }
  });

  // The card reads light and dark from the page.
  document.addEventListener("themechange", refresh);

  // A row's "Navigate" action changes the address, as it would in Home
  // Assistant. There is no dashboard to go to here.
  document.addEventListener("location-changed", () => history.back());

  // The household counts from today: a page left open follows the calendar.
  let shown = new Date().toDateString();
  setInterval(() => {
    const now = new Date().toDateString();
    if (now === shown) return;
    shown = now;
    refresh();
  }, 60000);

  $("#language").addEventListener("change", async (event) => {
    haLanguage = event.target.value;
    backend.setLanguage(haLanguage);
    refresh();
    syncHousehold();
    namePresets();
    await mountEditor();
  });

  syncHousehold();
  applyConfig(PRESETS[preset][0]);
  document.documentElement.classList.add("is-ready");
}

start();
