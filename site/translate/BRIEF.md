# Translation brief: the Annuals website

You translate the website of "Annuals", a Home Assistant integration with a
dashboard card: birthdays, anniversaries, public holidays, stock exchange days
and one-time events, each with the days left until it comes round.

Your language code is given to you as `<code>`. All paths start at the
repository's root (the folder that holds `site/` and `custom_components/`).
Use absolute paths in every tool call.

## What to read

1. `site/src/i18n/en.json` - the landing page (the source); `de.json` beside
   it is a finished translation and shows how short each text is meant to be.
2. `site/src/content/docs/en/*.md` - the 24 documentation pages (the source).
3. `site/translate/glossary/<code>.tsv` - the integration's and the card's own
   words: source, English, your language, labels first. This is what the user
   sees in Home Assistant, and the website must name things the same way. Read
   the short rows (the first 600) once, then search the file for each bold
   label you meet.
4. `site/translate/ha-words-docs.json`, key `<code>`: Home Assistant's own
   words, read from its frontend. Use exactly these.
5. `site/src/i18n/<code>.json` exists already, but its texts belong to another
   integration (a stock market ticker, or traffic reports). Reuse its wording
   for `nav`, `suggest`, `foot.unofficial`, `foot.more`, `foot.more_text`,
   `foot.thanks`, `docs.*`, `client.*` and every string whose English fits
   (tab names, Reset, Copy, "What the dashboard stores", "Only what you
   changed ..."). Write everything else anew from `en.json`.

## What to write

- `site/src/i18n/<code>.json`: overwritten, with the keys, nesting and order of
  `en.json`. Keys that `en.json` does not have go away.
- `site/src/content/docs/<code>/<page>.md`: one per English page, same names.

Write the pages one after the other, so that finished work is kept if you are
interrupted. Pages that already exist for your language are finished: check
them, do not write them again. Touch no other file; no git, no builds, no
servers (other translators work in the same folder). Put helper scripts into
your own new folder under the system's temp directory, named after your code.
Translate yourself; start no further agents and use no translation service.

## Rules

1. Translate everything a reader reads: texts, headings, table cells, image
   alt texts, the front matter's `title` and `description` (keep the keys and
   the double quotes; inside them use no straight double quotes).
2. Never change: file names, page paths in links, image paths, URLs, inline
   `code`, YAML, CSV and shell blocks (in YAML translate only `alias` texts and
   comments), entity ids, attribute and field names, `{name}`-style variables,
   the placeholders `{hub}`, `{settings}`, `{devices_services}`,
   `{add_integration}`, `{add_card}`, and `foot.coffee` ("Buy me a ☕/🍺" in
   every language).
3. `scenarios.birthday` holds `{name}`, which becomes a first name of your
   language. Build the sentence so that the name stands uninflected.
4. Names that stay: Annuals, Home Assistant, Marketplace (HACS), Companion
   App, Calendar Card Pro, Statistics Graph Chart Card, Material Design, the
   `holidays` library. Examples in the texts (Anna, Anna Miller, Thanksgiving,
   New York Stock Exchange) stay American; a holiday's name that the page
   quotes as data stays as quoted.
5. Every bold word of the user interface is the integration's own word, looked
   up in the glossary and written exactly so - also where the glossary kept it
   English. Home Assistant's words come from `ha-words-docs.json`. The
   blueprint's fields are English in Home Assistant: give them in your language
   with the English name in brackets. What you cannot find, translate naturally
   and name it in your report.
6. Tone: address the reader as the integration's texts do in your language.
   Plain sentences, no marketing, nothing added, nothing left out.
7. Anchors: a link such as `(../card-list/#row-columns)` points to a heading.
   The path stays; the part after `#` is the slug of YOUR translated heading:
   lower case, spaces to hyphens, punctuation removed, letters of any script
   (with their combining marks), digits, hyphens and underscores kept. The
   package `site/node_modules/github-slugger` computes it: use it.
   `#playground` stays as it is, and so does the heading `Marketplace (HACS)`.
8. The same Markdown: heading levels, tables with the same rows and columns,
   lists, bold, code, images.
9. The landing page's short pieces stay short: the six `hero.reasons` start
   with a figure of a few characters. `suggest.text` says, in your language,
   "This page is also available in <your language>."

## Check before you report

Run `node site/translate/check.cjs <code>`
and fix what it names until it says ok. It compares keys, placeholders, code,
link targets, images, headings, rows, lists and every anchor with English.

## Report

At most ten lines: what the check says, the interface words you could not
find, and anything in the English that looks wrong.
