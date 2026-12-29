DOMAIN = "annuals"

# Marks the single auto-created "Annuals" hub entry that owns the shared,
# cross-event entities (the per-type calendars, and any future global
# entities) - as opposed to the per-event entries, which own one sensor each.
CONF_HUB = "hub"
HUB_UNIQUE_ID = "annuals_hub"

CONF_EVENT_NAME = "name"
# Optional, non-holiday types only - see _entry_title/full_name in
# config_flow.py and sensor.py for how it combines with CONF_EVENT_NAME.
CONF_LAST_NAME = "last_name"
CONF_EVENT_TYPE = "type"
CONF_DAY = "day"
CONF_MONTH = "month"
CONF_YEAR = "year"
CONF_ICON = "icon"
CONF_VIP = "vip"
# A day of someone who has died (issue #16): kept and marked, never matched
# against a memorial - the day of death is often unknown, and a name is
# not an identity. Read on DECEASED_TYPES only; False everywhere else,
# however the form or a CSV spells it.
CONF_DECEASED = "deceased"

# One-time events only (TYPE_ONE_TIME): the last day of an event that spans
# several days - a holiday trip, a conference, a hospital stay. An ISO
# "YYYY-MM-DD" string rather than the day/month/year triple every other date
# here uses, because a one-time event's end is always a fully known, nearby
# date that a native date picker handles well; the split fields exist for
# reaching a birth year in 1970 without clicking back through the picker
# month by month, which simply doesn't apply.
#
# Absent on every single-day event and on everything created before this
# existed, which is the same thing: the event is its start date and nothing
# more. Never set on a recurring type - those repeat every year, so an end
# date in one specific year would be meaningless.
CONF_END_DATE = "end_date"

# Custom events only (TYPE_CUSTOM): a date that is a rule instead of a day -
# "the first Sunday in September". CONF_MONTH above says which month the
# rule applies to, so these two are all it takes; CONF_DAY is then not read,
# and is left exactly as it was, so clearing the rule puts the event back on
# the date it had.
#
# For the observances a public-holiday database does not carry, because they
# are not public holidays: Mother's Day, Father's Day and the like, which
# fall on a different date every year. Holidays that *are* in the database
# keep resolving from it as before (see dates.py) - nothing about importing
# them changes.
#
# Custom only, and enforced as such: every other type is one particular
# person's or couple's own date, which happened on the day it happened.
#
# Both are stored as ints, or as None where there is no rule. Absent
# entirely on every event created before this existed, which means the
# same thing.
CONF_NTH = "nth"
CONF_WEEKDAY = "weekday"

# "The last <weekday> of the month" - which is not "the fifth": three months
# in four have no fifth Sunday, so a fifth would quietly produce nothing in
# most years, while "last Monday in May" means the last one either way.
# Negative, so it can never be mistaken for a real 1..4.
NTH_LAST = -1

# What the two selectors offer, as the strings a select selector deals in.
# What the dropdown offers, and therefore what its translation keys are:
# hassfest requires every key to match [a-z0-9-_]+ and to not start with a
# hyphen, so "last" stands in for NTH_LAST here. The stored value, the CSV
# column and the sensor attribute all keep the number - see _nth_option and
# _nth_stored in config_flow.
NTH_LAST_OPTION = "last"
NTH_OPTIONS = ["1", "2", "3", "4", NTH_LAST_OPTION]
# What the CSV column accepts, which is the documented number rather than the
# dropdown's word (see the README's import table).
NTH_CSV_VALUES = ["1", "2", "3", "4", str(NTH_LAST)]

# Monday..Sunday, numbered as date.weekday() numbers them. In that order
# because that is the order the numbers have - not the order any one
# country starts its week in.
WEEKDAY_OPTIONS = [str(n) for n in range(7)]

# Marks an entry as created by a specific bulk-import mechanism, distinct from
# CONF_EVENT_TYPE (which holidays already overload for the same "find just
# these later" purpose - see async_step_remove_holidays). Only ever set to
# "ics" today, letting "Remove ICS-imported events" select just those entries
# without touching manually added or CSV-imported ones of the same type. Only
# set when an ICS row actually creates a *new* entry - never when it merely
# updates an existing one (see async_step_import_ics_review's duplicate
# handling), so updating a pre-existing event via ICS import doesn't
# retroactively make it bulk-removable as "an ICS import".
CONF_IMPORT_SOURCE = "import_source"

# A Home Assistant person whose picture stands for the event - the seven
# yearly types only, which are one particular person's own date. The
# sensor carries the picture as its entity_picture (see sensor.py), which
# is what the dashboard card and the reminder blueprint's notification
# show in place of the icon. Absent, or None, on every event without one.
CONF_PERSON = "person"

# Custom events only (TYPE_CUSTOM): repeat every N months or years from the
# stored day/month/year instead of once a year - a dentist every 6 months,
# a car inspection every 2 years, a passport every 10. Counted from the
# stored date, which therefore has to carry its year; the occurrence
# number is then the number of steps taken since it, the stored date
# itself being 0. Never combined with a weekday rule (see CONF_WEEKDAY):
# a rule is a yearly shape and an interval is not. Both None, or absent
# on every event created before this existed, means once a year as before.
CONF_INTERVAL = "interval"
CONF_INTERVAL_UNIT = "interval_unit"
INTERVAL_MONTHS = "months"
INTERVAL_YEARS = "years"
# What the unit dropdown offers - and therefore its translation keys.
INTERVAL_UNIT_OPTIONS = [INTERVAL_MONTHS, INTERVAL_YEARS]

# One-time events only (TYPE_ONE_TIME): a time of day, "HH:MM", for the
# concert at 20:00 and the flight at 06:15, and optionally when it ends.
# The end time falls on the end date where the event has one (see
# CONF_END_DATE), on the same day otherwise. The sensor's countdown stays
# a count of days - the time is carried as attributes, and it is the
# calendar entity and the dashboard card that show it. Absent, or None,
# on every event without one, which is every all-day event.
CONF_TIME = "time"
CONF_END_TIME = "end_time"

# One-time events only (TYPE_ONE_TIME): keep the event after it is over
# instead of removing it the following midnight (issue raised in the forum
# thread: a "days since" counter for a one-off milestone). CONF_KEEP_DAYS is
# how many days after its last day it then stays - removed the day after
# that many - and None means until it is deleted by hand. The number is only
# read while the switch is on, so switching it off and on again keeps it.
# While the event is kept, its sensor counts on past zero: -1 the day after,
# -2 the day after that, with the same figure, positive, as "days_since"
# (see sensor.py). Both absent on everything created before this existed,
# which is the behaviour from before: gone the midnight after it is over.
CONF_KEEP_AFTER = "keep_after"
CONF_KEEP_DAYS = "keep_days"

TYPE_BIRTHDAY = "birthday"
TYPE_ANNIVERSARY = "anniversary"
TYPE_NAME_DAY = "name_day"
TYPE_WEDDING_ANNIVERSARY = "wedding_anniversary"
TYPE_MEMORIAL = "memorial"
TYPE_PET_BIRTHDAY = "pet_birthday"
TYPE_WORK_ANNIVERSARY = "work_anniversary"
TYPE_CUSTOM = "custom"
TYPE_ONE_TIME = "one_time"
TYPE_HOLIDAY = "holiday"
# The types CONF_DECEASED applies to: the days that are a person's - or a
# pet's - own, which go on being kept once they are gone.
DECEASED_TYPES = (TYPE_BIRTHDAY, TYPE_NAME_DAY, TYPE_PET_BIRTHDAY, TYPE_WEDDING_ANNIVERSARY)
# The days a stock exchange is closed, or closes early - imported from the
# `holidays` library's market calendars (see dates.market_names). Stored
# exactly like a holiday, with the market's code where a holiday has its
# country, but its own type: a market's closed days are not holidays, and
# they get their own calendar, card filter and wording.
TYPE_MARKET = "market"

# The types whose events come from the `holidays` library rather than from
# a day and month of their own - imported, never typed in, and resolved per
# year (see dates.py). Everything about how such an entry works - its date,
# its name, its category, its identity - is the same for both; only what it
# is called differs.
LIBRARY_TYPES = (TYPE_HOLIDAY, TYPE_MARKET)

# The manually-addable types - offered in the "Add event"/"Edit event" type
# selector, CSV import, and the per-type "Annual Settings" milestone fields.
# TYPE_HOLIDAY is deliberately excluded: it has no day/month/year fields at
# all (see dates.py), so it's only ever created via the dedicated "Import
# public holidays" step (config_flow.py), never through this generic form.
EVENT_TYPES = [
    TYPE_BIRTHDAY,
    TYPE_ANNIVERSARY,
    TYPE_NAME_DAY,
    TYPE_WEDDING_ANNIVERSARY,
    TYPE_MEMORIAL,
    TYPE_PET_BIRTHDAY,
    TYPE_WORK_ANNIVERSARY,
    TYPE_CUSTOM,
    TYPE_ONE_TIME,
]

# The three shapes an event you add yourself can have, and which types
# belong to each. They differ in what a form can even sensibly ask for -
# a one-time event needs a year and can have an end date, a custom event
# can have a recurrence rule (see CONF_WEEKDAY), and the seven yearly
# types want neither - so "which shape" is asked first, on a menu, and
# each shape then gets a form carrying only its own fields. A config-flow
# form cannot show a field conditionally on another field in the same
# form, which is what made every event form carry every field before, each
# label having to explain which types it did not apply to.
#
# Together these are exactly EVENT_TYPES above, in the same order; the two
# lists are kept apart because EVENT_TYPES is also what CSV import accepts
# and what the dashboard card filters by, neither of which cares about the
# shape of a form.
GROUP_RECURRING = "recurring"
GROUP_ONE_TIME = "one_time"
GROUP_CUSTOM = "custom"

EVENT_TYPE_GROUPS = {
    GROUP_RECURRING: [
        TYPE_BIRTHDAY,
        TYPE_ANNIVERSARY,
        TYPE_NAME_DAY,
        TYPE_WEDDING_ANNIVERSARY,
        TYPE_MEMORIAL,
        TYPE_PET_BIRTHDAY,
        TYPE_WORK_ANNIVERSARY,
    ],
    GROUP_ONE_TIME: [TYPE_ONE_TIME],
    GROUP_CUSTOM: [TYPE_CUSTOM],
}

# The same, read the other way: which shape a stored event has, which is
# what editing one goes by. Holidays are not in it - they never reach the
# event form at all (see EVENT_TYPES above) - so a lookup has to carry its
# own fallback.
EVENT_TYPE_GROUP = {
    event_type: group
    for group, types in EVENT_TYPE_GROUPS.items()
    for event_type in types
}

# EVENT_TYPES minus TYPE_ONE_TIME, for the "Annual Settings" milestone-
# threshold form specifically - a one-time event never recurs, so there's no
# "which occurrence number counts as a milestone" question to ask for it (see
# async_step_annual_settings). Every other manually-addable type still gets a
# field there, same as before.
MILESTONE_EVENT_TYPES = [t for t in EVENT_TYPES if t != TYPE_ONE_TIME]

# Every type that gets its own aggregate per-type calendar (calendar.py) -
# EVENT_TYPES plus holiday, which still deserves a calendar.annuals_holiday
# even though it's not manually addable the same way.
ALL_EVENT_TYPES = EVENT_TYPES + [TYPE_HOLIDAY, TYPE_MARKET]

# Default MDI icon per type - overridable per event via the optional "icon" field.
# For TYPE_HOLIDAY this is only the fallback when a holiday's category has no
# entry in CATEGORY_ICONS below - holidays are normally icon'd by category.
TYPE_ICONS = {
    TYPE_BIRTHDAY: "mdi:cake-variant",
    TYPE_ANNIVERSARY: "mdi:calendar-star",
    TYPE_NAME_DAY: "mdi:calendar-account",
    TYPE_WEDDING_ANNIVERSARY: "mdi:ring",
    TYPE_MEMORIAL: "mdi:candle",
    TYPE_PET_BIRTHDAY: "mdi:paw",
    TYPE_WORK_ANNIVERSARY: "mdi:briefcase",
    TYPE_CUSTOM: "mdi:calendar-heart",
    TYPE_ONE_TIME: "mdi:timer-sand",
    TYPE_HOLIDAY: "mdi:flag-variant",
    TYPE_MARKET: "mdi:chart-line",
}

# Holiday config-entry keys (TYPE_HOLIDAY events only) - identify a holiday by
# where it comes from (country/subdivision/category, all from the `holidays`
# PyPI library) and a stable per-holiday key, rather than by day/month/year
# like every other type. See dates.py for how a holiday's actual date is
# resolved live from these, per year, instead of being stored.
CONF_COUNTRY = "country"
CONF_SUBDIVISION = "subdivision"
CONF_CATEGORY = "category"
CONF_LANGUAGE = "language"
CONF_HOLIDAY_KEY = "holiday_key"
# Holidays only - {language code: name} the user typed in themselves, taking
# precedence over whatever the `holidays` library resolves for that language.
# Two things it's there for: a language the library has no names in at all
# (importing French holidays onto a German dashboard is the usual case), and
# wording the library is simply inconsistent about ("Assumption Day" in one
# country, "Assumption Of Mary Day" in the next). Only ever holds languages
# actually filled in - anything absent falls back to the library, so an entry
# nobody has touched carries nothing.
CONF_NAME_TRANSLATIONS = "name_translations"
# TYPE_MARKET only - the same for a market day's name, which is its status
# ("European Central Bank closed", see CONF_MARKET_STATUS). On a market day
# CONF_NAME_TRANSLATIONS translates its reason, the holiday it falls on.
CONF_STATUS_TRANSLATIONS = "status_translations"

# The languages a holiday name can be translated into - the same 17 this
# integration and its dashboard card are themselves translated into (one
# file each in translations/), so a name can always be provided for whatever
# language a viewer is actually reading the card in.
NAME_TRANSLATION_LANGUAGES = [
    "en",
    "de",
    "fr",
    "nl",
    "pl",
    "es",
    "it",
    "pt-BR",
    "ru",
    "sv",
    "zh-Hans",
    "zh-Hant",
    "cs",
    "nb",
    "da",
    "tr",
    "sk",
    "lt",
]
# Whether this entry tracks a holiday's practically-observed (weekend-shifted)
# date rather than its literal one - see dates.holiday_occurrence_in_year.
# Absent (.get(..., False)) on every entry imported before this field
# existed, which is exactly the "literal date" behaviour they already had.
CONF_HOLIDAY_OBSERVED = "holiday_observed"

# --- Multi-day breaks (school holidays) -----------------------------------
#
# Most holidays are a single day, and the fields above describe them fully.
# Some categories - "school" above all - instead list every calendar day of a
# multi-week break under one name, e.g. "Sommerferien" on 45 consecutive
# dates. Those three fields pin an entry to one specific piece of such a
# break; see dates.holiday_break_blocks for how the pieces are worked out.
#
# CONF_HOLIDAY_SPAN says *which* piece: the break's first day (SPAN_START),
# its last day (SPAN_END), or one individual day of it (SPAN_DAY, together
# with CONF_HOLIDAY_DAY below). Absent on every single-day holiday and on
# everything imported before this existed - which resolves exactly as it
# always did, to the first listed day.
CONF_HOLIDAY_SPAN = "holiday_span"
SPAN_START = "start"
SPAN_END = "end"
SPAN_DAY = "day"

# Which block of the break, when one name covers several separate blocks in
# the same year - Bavaria files both its February and its Easter break under
# "Oster-/Frühjahrsferien", and they are genuinely two different holidays.
# 0-based, chronological, counting only blocks that *start* in the entry's
# year (so a break running across New Year belongs to the year it starts in
# and stays one block rather than being torn in two).
CONF_HOLIDAY_BLOCK = "holiday_block"

# For SPAN_DAY only: 0-based offset from the block's first day. Stored as an
# offset rather than a date because a holiday entry never stores dates (see
# dates.py) - the break moves every year, and so does each day inside it.
CONF_HOLIDAY_DAY = "holiday_day"

# The rendered, already-translated decoration that marks which part of a break
# this entry is: "(Beginn)", "(2) (Ende)", "(Tag 3)". Stored rather than
# rebuilt on every read, for two reasons: dates.py has no access to Home
# Assistant's translations, and an entry must not rename itself later because
# the server language changed. Fixed in the language the import ran in - see
# helpers.async_span_labels.
CONF_HOLIDAY_SUFFIX = "holiday_suffix"

# TYPE_MARKET only - what the day is for the market, as the entry's name:
# "New York Stock Exchange closed", "New York Stock Exchange closes at 1:00
# PM". Rendered once, in the server's language, when the day is imported
# (see helpers.market_status_text), and fixed from then on like a break's
# suffix above. The holiday the day is for - "Thanksgiving Day" - stays in
# CONF_EVENT_NAME and is resolved per year like any holiday's name; it is
# what the card shows where a type stands (the sensor's `reason`).
CONF_MARKET_STATUS = "market_status"

# Icon per `holidays` library category - every category value the library
# defines across its entire country set, confirmed exhaustively (not
# guessed) by scanning `holidays.countries`' supported_categories at
# 2026-08-08: mostly public/bank/government/school-type categories, plus a
# handful of religious ones (some countries), and - only for North Macedonia
# (albanian/bosnian/roma/serbian/turkish/vlach), Iraq (sabian/yazidi),
# Switzerland/Sweden (de_facto), Austria (protestant), Argentina (armenian) -
# ethnic/minority-specific ones. Falls back to TYPE_ICONS[TYPE_HOLIDAY] for
# any category not listed here (defensive only - the list above should
# already be exhaustive; re-run the same scan if the `holidays` dependency
# is ever upgraded and a country's categories change), and the frontend
# additionally falls back to a humanized version of the raw value instead of
# ever showing a blank or untranslated label (see annuals-card.js).
CATEGORY_ICONS = {
    "public": "mdi:flag-variant",
    "bank": "mdi:bank",
    "government": "mdi:bank-outline",
    "school": "mdi:school",
    "optional": "mdi:calendar-question",
    "optional_women": "mdi:human-female",
    "unofficial": "mdi:calendar-remove",
    "de_facto": "mdi:calendar-check-outline",
    "half_day": "mdi:clock-time-four",
    "armed_forces": "mdi:shield-star",
    "workday": "mdi:briefcase-clock",
    "catholic": "mdi:cross",
    "christian": "mdi:cross",
    "protestant": "mdi:book-cross",
    "orthodox": "mdi:cross-outline",
    "hebrew": "mdi:star-david",
    "islamic": "mdi:mosque",
    "hindu": "mdi:om",
    "sabian": "mdi:water-outline",
    "yazidi": "mdi:star-four-points-outline",
    "albanian": "mdi:account-group",
    "armenian": "mdi:account-group",
    "bosnian": "mdi:account-group",
    "roma": "mdi:account-group",
    "serbian": "mdi:account-group",
    "turkish": "mdi:account-group",
    "vlach": "mdi:account-group",
}

# The same for a stock exchange's days (TYPE_MARKET): a closed market is not
# a public holiday, so it does not take the flag.
MARKET_CATEGORY_ICONS = {
    "public": "mdi:chart-line",
    "half_day": "mdi:clock-time-four",
    "restricted_settlement": "mdi:cash-remove",
}

# Recomputed hourly regardless, but a poll landing e.g. 23:50 would otherwise
# leave a stale "days until" count showing for up to an hour past local
# midnight - see the dedicated midnight refresh in __init__.py instead.
SCAN_INTERVAL_HOURS = 1

# hass.data[DOMAIN][DATA_SENSORS] - the set of currently-added AnnualEventSensor
# instances, so the midnight refresh (__init__.py) can force them all to
# recompute "days until" right after local midnight instead of waiting for
# their next hourly poll.
DATA_SENSORS = "sensors"

# hass.data[DOMAIN][DATA_TYPE_LABELS] / [DATA_REMINDER_STRINGS] - cached once
# per HA run (see __init__.py's async_setup_entry, populated before any
# sensor is constructed) since the translation lookup itself is async and
# AnnualEventSensor._update_state/_update_holiday_state below are sync -
# reused for the "type_label"/"reminder_message" sensor attributes.
DATA_TYPE_LABELS = "type_labels"
DATA_REMINDER_STRINGS = "reminder_strings"

# hass.data[DOMAIN][DATA_TODO_MATCHES] - {sensor entity_id: True} for every
# event that currently has at least one open to-do item matched to it (see
# todo_match.py). Read synchronously by AnnualEventSensor._update_state for
# its "todo" attribute, for the same reason as the two caches above: the
# matching itself needs an async service call, the attribute build doesn't.
# Absent/missing entity_id simply means False.
DATA_TODO_MATCHES = "todo_matches"

# hass.data[DOMAIN][DATA_TODO_UNSUB] - the state-change listener currently
# watching the configured to-do lists, so reconfiguring them (or unloading
# the hub) can detach the old one before attaching a new one.
DATA_TODO_UNSUB = "todo_unsub"

# hass.data[DOMAIN][DATA_TODO_DEBOUNCER] - coalesces refresh requests, since
# setting up config entries is bursty (a holiday import creates dozens back
# to back) and each full re-match reads every configured list.
DATA_TODO_DEBOUNCER = "todo_debouncer"

# Hub-entry options key prefix for the per-type "important" occurrence-number
# thresholds ("Annual Settings"), e.g. "important_thresholds_birthday". Kept
# per-type since a milestone like "25" means something different for a
# birthday than for a work anniversary.
CONF_IMPORTANT_THRESHOLDS = "important_thresholds"

# Hub-entry options key holding the todo.* entity ids whose open items feed
# the "todo" sensor attribute (see todo_match.py). Hub-level rather than
# per-event: the attribute belongs to the sensor, which every dashboard and
# automation shares. Deliberately separate from the dashboard card's own
# `todo_lists` card option, which the card needs anyway to fetch the items
# it offers to tick off - the two are usually set to the same lists, but
# neither depends on the other.
CONF_TODO_LISTS = "todo_lists"

# Sensible starting milestones per event type, shown pre-filled in the
# "Annual Settings" options step and fully user-editable from there. Round
# numbers plus the traditional "special" birthdays (65/75/85/95); work
# anniversaries in 5-year steps; wedding/memorial anniversaries at the
# customary milestone years. Types with no cultural convention for a
# milestone (name day, custom) default to empty. TYPE_ONE_TIME isn't in
# MILESTONE_EVENT_TYPES at all (see above) - the "" here is only ever read as
# a fallback default value, never actually shown as its own field.
DEFAULT_IMPORTANT_THRESHOLDS = {
    TYPE_BIRTHDAY: "18,21,30,40,50,60,65,70,75,80,85,90,95,100",
    TYPE_ANNIVERSARY: "10,20,25,30,40,50,60,70,75,80,90,100",
    TYPE_NAME_DAY: "",
    TYPE_WEDDING_ANNIVERSARY: "1,5,10,15,20,25,30,40,50,60,65,70",
    TYPE_MEMORIAL: "1,5,10,15,20,25,30,40,50",
    TYPE_PET_BIRTHDAY: "1,5,10,15,20",
    TYPE_WORK_ANNIVERSARY: "5,10,15,20,25,30,35,40,45,50",
    TYPE_CUSTOM: "",
    TYPE_ONE_TIME: "",
    TYPE_HOLIDAY: "",
    TYPE_MARKET: "",
}
