// What makes this site the site of one integration. The layouts, the
// stylesheet and the pages' routes are the same in every repository; a new
// integration changes this file, the language files and the content folder.
export const SITE = {
  name: "Annuals",
  domain: "annuals",
  repo: "https://github.com/somansch/annuals",
  marketplace:
    "https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration",
  coffee: "https://buymeacoffee.com/ou4lgpvlju",
  // The page with all of somansch's integrations.
  hub: "https://somansch.github.io/",
  // The landing page's live demo. false: a site without one.
  demo: true,
};

// The documentation's side bar: fixed groups, in this order. A group
// without pages is not shown. Each entry is a file of that name in
// src/content/docs/<language>/; "overview" is the documentation's first page.
export const SIDEBAR = [
  { group: "start", pages: ["overview", "installation", "setup"] },
  {
    group: "features",
    pages: ["events", "one-time", "settings", "import-csv", "import-calendar", "holidays", "stock-exchange", "export", "special-days"],
  },
  { group: "entities", pages: ["entities"] },
  { group: "automations", pages: ["blueprint", "automations"] },
  { group: "card", pages: ["card", "card-editor", "card-settings", "card-list", "card-navigation", "card-timeline", "card-design", "card-css"] },
  { group: "help", pages: ["help"] },
];

// The languages the card speaks, for the demo's own language field.
export const CARD_LANGUAGES = {
  en: "English", de: "Deutsch", fr: "Français", nl: "Nederlands", pl: "Polski", es: "Español", it: "Italiano",
  "pt-BR": "Português (Brasil)", ru: "Русский", sv: "Svenska", "zh-Hans": "简体中文", "zh-Hant": "繁體中文",
  cs: "Čeština", nb: "Norsk bokmål", da: "Dansk", tr: "Türkçe", sk: "Slovenčina", lt: "Lietuvių",
};
