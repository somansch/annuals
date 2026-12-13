"""Writes the demo's holidays and stock exchange days, per language.

Runs where Annuals and the `holidays` library are installed, with the folder
above custom_components as the working directory, and prints the JSON for
src/demo/holidays.json:

    python3 holidays.py > holidays.json
"""

import json
import re
import sys
from datetime import date

sys.path.insert(0, ".")

import holidays  # noqa: E402

from custom_components.annuals.dates import market_names, market_reason, market_status  # noqa: E402

YEARS = range(2025, 2037)
# The page's language: its country, and the exchange shown with it. The
# European Central Bank's calendar stands in where the library has no
# exchange of the country's own.
PLACES = {
    "en": ("US", "XNYS"),
    "de": ("DE", "XETR"),
    "fr": ("FR", "ENX"),
    "nl": ("NL", "ENX"),
    "pl": ("PL", "XWAR"),
    "es": ("ES", "XMAD"),
    "it": ("IT", "ENX"),
    "pt-BR": ("BR", "BVMF"),
    "ru": ("RU", "XECB"),
    "sv": ("SE", "XECB"),
    "zh-Hans": ("CN", "XSHG"),
    "zh-Hant": ("TW", "XTAI"),
    "cs": ("CZ", "XECB"),
    "nb": ("NO", "XECB"),
    "da": ("DK", "XECB"),
    "tr": ("TR", "XIST"),
    "sk": ("SK", "XECB"),
    "lt": ("LT", "XECB"),
}
# The European Central Bank's days have English names only. Each takes the
# name its country gives that date; these are the ones without a public
# holiday there.
REASONS = {
    "ru": {
        "New Year's Day": "Новый год",
        "Good Friday": "Страстная пятница",
        "Easter Monday": "Пасхальный понедельник",
        "Labour Day": "Праздник Весны и Труда",
        "Christmas Day": "Рождество",
        "Christmas Holiday": "Второй день Рождества",
    },
    "da": {"Labour Day": "1. maj"},
    "lt": {"Good Friday": "Didysis penktadienis"},
}
# A day off instead of another one is not a holiday of its own.
SUBSTITUTE = re.compile(r"observed|перенесено|выходной|Выходной|补假|補假|调休|調休|調整", re.I)


def own_language(calendar, code):
    """The library's code for the page's language, None where it has none."""
    wanted = {"nb": "no", "zh-Hans": "zh_CN", "zh-Hant": "zh_TW", "pt-BR": "pt_BR"}.get(code, code)
    supported = calendar.supported_languages or ()
    return next((lang for lang in supported if lang == wanted or lang.split("_")[0] == wanted), None)


def named(calendar):
    """{name: [dates]}, the names of one day taken apart."""
    found = {}
    for day, names in sorted(calendar.items()):
        for name in names.split("; "):
            if not SUBSTITUTE.search(name):
                found.setdefault(name, []).append(day)
    return found


def spoken(make, code, category):
    """The days by name, in the page's language, else in English."""
    base = make(None, category)
    lang = own_language(base, code) or ("en_US" if "en_US" in (base.supported_languages or ()) else None)
    return named(make(lang, category)), named(base)


def local_reason(code, reason, dates, days):
    """A European Central Bank day by its country's own name."""
    if reason in REASONS.get(code, {}):
        return REASONS[code][reason]
    same = [name for name, own in days.items() if len({d.isoformat() for d in own} & set(dates)) > 6]
    return same[-1] if same else reason


out = {}
for code, (country, market) in PLACES.items():
    days, _ = spoken(
        lambda lang, cat: holidays.country_holidays(country, years=YEARS, language=lang, categories=cat), code, "public"
    )
    trading = []

    def exchange(lang, cat):
        return holidays.financial_holidays(market, years=YEARS, language=lang, categories=cat)

    for category in ("public", "half_day"):
        if category not in exchange(None, None).supported_categories:
            continue
        local, base = spoken(exchange, code, category)
        merged = {}
        for name, dates in local.items():
            key = next((k for k, d in base.items() if dates[0] in d), name)
            kind, hour, minute, zone = market_status(market, category, key, dates[-1].year)
            row = merged.setdefault((market_reason(name), kind), [market_reason(name), category, kind, None, []])
            if hour is not None:
                row[3] = [hour, minute or 0, zone]
            row[4] = sorted({*row[4], *(d.isoformat() for d in dates)})
        trading += merged.values()
    # A day there was once or twice is no yearly event.
    days = {name: dates for name, dates in days.items() if len(dates) > 2}
    trading = [row for row in trading if len(row[4]) > 2]
    if market == "XECB":
        for row in trading:
            row[0] = local_reason(code, row[0], row[4], days)
    out[code] = {
        "country": country,
        "holidays": [[name, [d.isoformat() for d in dates]] for name, dates in days.items()],
        "market": {"code": market, "name": market_names()[market], "days": trading},
    }
print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
