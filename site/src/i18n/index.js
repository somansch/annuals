// The page's languages. A new one: add its file here, and its code to
// `locales` in astro.config.mjs.
import en from "./en.json";
import de from "./de.json";
import fr from "./fr.json";
import nl from "./nl.json";
import pl from "./pl.json";
import es from "./es.json";
import it from "./it.json";
import ptBR from "./pt-BR.json";
import ru from "./ru.json";
import sv from "./sv.json";
import zhHans from "./zh-Hans.json";
import zhHant from "./zh-Hant.json";
import cs from "./cs.json";
import nb from "./nb.json";
import da from "./da.json";
import tr from "./tr.json";
import sk from "./sk.json";
import lt from "./lt.json";
import haWords from "./ha-words.json";

export const DEFAULT_LOCALE = "en";
export const LOCALES = {
  en: { name: "English", strings: en },
  de: { name: "Deutsch", strings: de },
  fr: { name: "Français", strings: fr },
  nl: { name: "Nederlands", strings: nl },
  pl: { name: "Polski", strings: pl },
  es: { name: "Español", strings: es },
  it: { name: "Italiano", strings: it },
  "pt-BR": { name: "Português (Brasil)", strings: ptBR },
  ru: { name: "Русский", strings: ru },
  sv: { name: "Svenska", strings: sv },
  "zh-Hans": { name: "简体中文", strings: zhHans },
  "zh-Hant": { name: "繁體中文", strings: zhHant },
  cs: { name: "Čeština", strings: cs },
  nb: { name: "Norsk bokmål", strings: nb },
  da: { name: "Dansk", strings: da },
  tr: { name: "Türkçe", strings: tr },
  sk: { name: "Slovenčina", strings: sk },
  lt: { name: "Lietuvių", strings: lt },
};

// The page's address in a language, below the site's base.
export function localeUrl(base, locale) {
  return locale === DEFAULT_LOCALE ? base : `${base}${locale}/`;
}

// Home Assistant's own menu words, read from its frontend, put into a text.
export function withHaWords(locale, text) {
  const words = haWords[locale] || haWords.en;
  return text.replace(/\{(\w+)\}/g, (match, key) => words[key] || match);
}

// A documentation page's address below its language's root.
export function docPath(slug) {
  return slug === "overview" ? "docs/" : `docs/${slug}/`;
}
