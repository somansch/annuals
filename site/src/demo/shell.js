// What every page of the site does: light and dark, and the language.
const $ = (selector) => document.querySelector(selector);
const SHELL = JSON.parse($("#shell").textContent);

function store(key, value) {
  try {
    localStorage.setItem(key, value);
  } catch (err) {
    // A private window: the choice lasts for this visit.
  }
}

function stored(key) {
  try {
    return localStorage.getItem(key);
  } catch (err) {
    return null;
  }
}

$("#theme").addEventListener("click", () => {
  const theme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = theme;
  store("theme", theme);
  document.dispatchEvent(new CustomEvent("themechange"));
});

const select = $("#site-language");
select.addEventListener("change", () => {
  const option = select.selectedOptions[0];
  store("language", option.value);
  location.href = option.dataset.url + location.hash;
});

// The page never switches by itself. Once, it says that it exists in the
// browser's language too.
(function suggestLanguage() {
  const here = document.documentElement.lang;
  if (stored("language")) return;
  // A browser's code to one of the page's: Chinese by its script, Portuguese
  // as the one edition there is, Norwegian under both of its codes,
  // everything else by its first part.
  const pageCode = (code) => {
    const lower = code.toLowerCase();
    const head = lower.split("-")[0];
    if (head === "zh") return /hant|tw|hk|mo/.test(lower) ? "zh-Hant" : "zh-Hans";
    if (head === "pt") return "pt-BR";
    return head === "no" || head === "nn" ? "nb" : head;
  };
  const wanted = (navigator.languages || [navigator.language || ""]).map(pageCode);
  const first = wanted.find((code) => SHELL.locales.some((locale) => locale.code === code));
  if (!first || first === here) return;
  const locale = SHELL.locales.find((item) => item.code === first);
  $("#suggest-text").textContent = locale.suggest.text;
  const go = $("#suggest-go");
  go.textContent = locale.suggest.go;
  go.href = locale.url;
  go.addEventListener("click", () => store("language", locale.code));
  const close = $("#suggest-close");
  close.setAttribute("aria-label", locale.suggest.close);
  close.addEventListener("click", () => {
    store("language", here);
    $("#suggest").hidden = true;
  });
  $("#suggest").hidden = false;
})();
