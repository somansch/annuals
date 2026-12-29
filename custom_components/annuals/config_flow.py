from __future__ import annotations

import csv
from datetime import date, datetime, timedelta
from functools import lru_cache
import io
import logging
import re

import holidays as holidays_lib
from icalendar import Calendar
import vobject
import voluptuous as vol

from homeassistant.components.file_upload import process_uploaded_file
from homeassistant.data_entry_flow import section
from homeassistant.components.http.auth import async_sign_path
from homeassistant.config_entries import ConfigEntry, SOURCE_IMPORT, ConfigFlow, OptionsFlow
from homeassistant.core import HomeAssistant, callback
# The same list CountrySelector validates the submitted value against - see
# _SUPPORTED_HOLIDAY_COUNTRIES below for why this has to be consulted here.
from homeassistant.generated.countries import COUNTRIES
from homeassistant.helpers.selector import selector

from .const import (
    CONF_CATEGORY,
    CONF_COUNTRY,
    CONF_DAY,
    CONF_END_DATE,
    CONF_END_TIME,
    CONF_EVENT_NAME,
    CONF_EVENT_TYPE,
    CONF_HOLIDAY_BLOCK,
    CONF_HOLIDAY_DAY,
    CONF_HOLIDAY_KEY,
    CONF_HOLIDAY_OBSERVED,
    CONF_HOLIDAY_SPAN,
    CONF_HOLIDAY_SUFFIX,
    CONF_MARKET_STATUS,
    CONF_STATUS_TRANSLATIONS,
    CONF_HUB,
    CONF_ICON,
    CONF_IMPORTANT_THRESHOLDS,
    CONF_IMPORT_SOURCE,
    CONF_INTERVAL,
    CONF_INTERVAL_UNIT,
    CONF_KEEP_AFTER,
    CONF_KEEP_DAYS,
    CONF_LANGUAGE,
    CONF_LAST_NAME,
    CONF_MONTH,
    CONF_NAME_TRANSLATIONS,
    CONF_NTH,
    CONF_PERSON,
    CONF_SUBDIVISION,
    CONF_TIME,
    CONF_TODO_LISTS,
    CONF_DECEASED,
    CONF_VIP,
    DECEASED_TYPES,
    CONF_WEEKDAY,
    CONF_YEAR,
    INTERVAL_UNIT_OPTIONS,
    DEFAULT_IMPORTANT_THRESHOLDS,
    DOMAIN,
    EVENT_TYPES,
    EVENT_TYPE_GROUP,
    EVENT_TYPE_GROUPS,
    GROUP_CUSTOM,
    GROUP_ONE_TIME,
    GROUP_RECURRING,
    HUB_UNIQUE_ID,
    DATA_TYPE_LABELS,
    MILESTONE_EVENT_TYPES,
    NAME_TRANSLATION_LANGUAGES,
    NTH_CSV_VALUES,
    NTH_LAST,
    NTH_LAST_OPTION,
    NTH_OPTIONS,
    SPAN_DAY,
    SPAN_END,
    SPAN_START,
    TYPE_BIRTHDAY,
    TYPE_CUSTOM,
    LIBRARY_TYPES,
    TYPE_HOLIDAY,
    TYPE_MARKET,
    TYPE_ONE_TIME,
    TYPE_WEDDING_ANNIVERSARY,
    WEEKDAY_OPTIONS,
)
from .dates import (
    _holiday_calendar,
    holiday_source_label,
    is_market,
    market_reason,
    market_status,
    library_calendar,
    market_names,
    holiday_break_blocks,
    confirmed_name,
    holiday_base,
    holiday_break_names,
    holiday_days,
    known_holiday_base,
    holiday_display_name,
    holiday_key_from_name,
    holiday_label,
    holiday_name_on,
    holiday_occurrence_in_year,
    holiday_span_kwargs,
    next_holiday_occurrence,
    split_holiday_names,
    parse_iso_date,
    subdivision_name,
    time_text,
)
from .helpers import (
    async_break_note,
    async_category_labels,
    holiday_date,
    merge_group,
    mergeable,
    outranks,
    async_event_type_labels,
    async_market_status_labels,
    async_span_labels,
    event_title,
    market_status_text,
    export_csv_text,
    full_name,
    holiday_identity,
    holiday_span_suffix,
    hub_title,
    library_language,
    translations_csv_text,
    ui_language,
)
from .http import EXPORT_CSV_URL, EXPORT_TRANSLATIONS_URL
from .todo_match import async_setup_todo_tracking

_LOGGER = logging.getLogger(__name__)

_MONTH_OPTIONS = [str(m) for m in range(1, 13)]
_CSV_REQUIRED_COLUMNS = {"name", "type", "day", "month"}

# Form-only field name for the "which categories to import" multi-select in
# the holiday-import options step - not a CONF_ constant since it's never
# stored as-is on a config entry; each imported entry gets exactly one
# CONF_CATEGORY (see _build_holiday_rows).
FORM_CATEGORIES = "categories"

# Form-only section names grouping the "Annual Settings" step's two unrelated
# halves under their own heading and explanation. Like FORM_CATEGORIES above
# these are never stored: the payload they nest is flattened straight back
# out (see async_step_annual_settings), so the option keys themselves are
# unchanged and no migration is needed.
_SECTION_IMPORTANT_EVENTS = "important_events"
_SECTION_TODO = "todo"

# Form-only field names for the "which date(s) to import" toggles in the
# holiday-import options step - each ends up as CONF_HOLIDAY_OBSERVED (False/
# True respectively) on the entries the two toggles produce, not stored under
# these names themselves. Default mirrors what every entry imported before
# this feature existed already behaved like: the literal date only.
FORM_INCLUDE_ACTUAL = "include_actual"
FORM_INCLUDE_OBSERVED = "include_observed"

# The same idea for multi-day breaks (school holidays): which parts of a
# break to create entries for - its first day, its last day, and/or one entry
# per day in between. Each ends up as CONF_HOLIDAY_SPAN on the entries it
# produces; see const.py and dates.holiday_break_blocks.
FORM_BREAK_START = "break_start"
FORM_BREAK_END = "break_end"
FORM_BREAK_DAYS = "break_days"

# Form-only field name for the holiday-import selection step: which of the
# holidays the options step produced actually get imported. Its values are
# indexes into the queued rows, not stored anywhere.
FORM_HOLIDAYS = "holidays"

# Form-only field name for a market day's reason in the holiday-name step
# (see CONF_STATUS_TRANSLATIONS) - stored as CONF_NAME_TRANSLATIONS.
FORM_REASON = "reason"

# Form-only field name for the market picker of the stock-exchange import.
# What it picks is stored as CONF_COUNTRY, like a country (see
# dates.market_names).
CONF_MARKET = "market"

# Every country code the `holidays` library supports that HA's built-in
# country selector will actually accept, which is narrower than "everything
# two letters long" in two ways.
#
# The library also registers 3-letter ISO 3166-1 alpha-3 aliases for the same
# countries; the length check drops those, so each country is offered once.
#
# COUNTRIES is what CountrySelector itself validates the submitted value
# against, and two of the library's 2-letter codes are not in it:
#
#   UK - the library's own alias for the United Kingdom, whose ISO 3166-1
#        alpha-2 code is GB. Both are registered, so without this the picker
#        listed the UK twice and choosing the alias was rejected by the
#        selector with "Value UK is not a valid option" - an option that
#        could be picked but never submitted. GB is offered instead and
#        covers exactly the same four subdivisions.
#   XK - Kosovo, which has no official alpha-2 code at all (XK is
#        user-assigned), so HA does not know it and it cannot be offered
#        here. Its holidays stay unreachable through this form.
#
# Intersecting rather than listing the two by name, so a future library
# release adding another non-ISO code can't reintroduce the same dead option.
_SUPPORTED_HOLIDAY_COUNTRIES = sorted(
    code
    for code in holidays_lib.list_supported_countries()
    if len(code) == 2 and code in COUNTRIES
)

def _event_type_selector(options: list[str]):
    """The types one shape of event can be (see EVENT_TYPE_GROUPS).

    A list of one for the one-time and custom shapes: the dropdown is then
    a statement rather than a choice, but the form still says what it is
    editing, and nothing on it can be switched to a type its fields do not
    fit.
    """
    return selector(
        {
            "select": {
                "options": options,
                "translation_key": "event_type",
                "mode": "dropdown",
            }
        }
    )


# What an imported entry can be: every yearly type, plus custom - which is
# what a vCard date with a label of its own is proposed as (see
# _default_type_for_label). An import carries a day and a month, and only
# sometimes a year, so a one-time event - which needs a year - is not offered.
_IMPORT_EVENT_TYPES = [*EVENT_TYPE_GROUPS[GROUP_RECURRING], TYPE_CUSTOM]


def _month_selector():
    return selector(
        {
            "select": {
                "options": _MONTH_OPTIONS,
                "translation_key": "month",
                "mode": "dropdown",
            }
        }
    )


def _nth_selector():
    return selector(
        {
            "select": {
                "options": NTH_OPTIONS,
                "translation_key": "nth",
                "mode": "dropdown",
            }
        }
    )


def _weekday_selector():
    return selector(
        {
            "select": {
                "options": WEEKDAY_OPTIONS,
                "translation_key": "weekday",
                "mode": "dropdown",
            }
        }
    )


def _rule_fields(defaults: dict) -> dict:
    """The two halves of a recurrence rule (see CONF_WEEKDAY in const.py).

    On the custom event's own form and on no other, which is what asking
    for the shape of the event first (see EVENT_TYPE_GROUPS) buys: the
    fields are only built where they can apply.

    Both optional: leaving them empty is the plain day/month event a
    custom event has always been, which is what most of them are.
    """
    return {
        vol.Optional(
            CONF_NTH,
            description={"suggested_value": _nth_option(defaults.get(CONF_NTH))},
        ): _nth_selector(),
        vol.Optional(
            CONF_WEEKDAY,
            description={"suggested_value": _as_option(defaults.get(CONF_WEEKDAY))},
        ): _weekday_selector(),
    }


def _person_field(defaults: dict, group: str) -> dict:
    """The person whose picture stands for the event (see CONF_PERSON) -
    the seven yearly types only, each of which is one person's own date.
    No default=, for the same reason as the last name: an emptied optional
    field is left out of the submitted payload, and a schema default would
    silently put the old person back.
    """
    if group != GROUP_RECURRING:
        return {}
    return {
        vol.Optional(
            CONF_PERSON,
            description={"suggested_value": defaults.get(CONF_PERSON)},
        ): selector({"entity": {"domain": "person"}})
    }


def _interval_fields(defaults: dict) -> dict:
    """Every N months or years (see CONF_INTERVAL in const.py) - on the
    custom event's own form, next to the rule it cannot be combined with.
    Both optional: left empty, the event repeats once a year as before.
    """
    return {
        vol.Optional(
            CONF_INTERVAL,
            description={"suggested_value": defaults.get(CONF_INTERVAL)},
        ): selector({"number": {"min": 1, "max": 120, "mode": "box"}}),
        vol.Optional(
            CONF_INTERVAL_UNIT,
            description={"suggested_value": defaults.get(CONF_INTERVAL_UNIT)},
        ): selector(
            {
                "select": {
                    "options": INTERVAL_UNIT_OPTIONS,
                    "translation_key": "interval_unit",
                    "mode": "dropdown",
                }
            }
        ),
    }


def _time_fields(defaults: dict, group: str) -> dict:
    """A time of day and an end time (see CONF_TIME) - one-time events only,
    the one shape that is a particular day rather than a yearly date.
    """
    if group != GROUP_ONE_TIME:
        return {}
    return {
        vol.Optional(
            CONF_TIME,
            description={"suggested_value": defaults.get(CONF_TIME)},
        ): selector({"time": {}}),
        vol.Optional(
            CONF_END_TIME,
            description={"suggested_value": defaults.get(CONF_END_TIME)},
        ): selector({"time": {}}),
    }


def _keep_fields(defaults: dict, group: str) -> dict:
    """Keep the event after it is over, and for how many days (see
    CONF_KEEP_AFTER) - one-time events only, the one shape that is ever
    removed on its own.

    The number has no default= for the same reason as the year: an emptied
    field is left out of the payload, and a default would put the stored
    number straight back, so "kept for 30 days" could never become "kept".
    """
    if group != GROUP_ONE_TIME:
        return {}
    return {
        vol.Optional(
            CONF_KEEP_AFTER, default=bool(defaults.get(CONF_KEEP_AFTER, False))
        ): selector({"boolean": {}}),
        vol.Optional(
            CONF_KEEP_DAYS,
            description={"suggested_value": defaults.get(CONF_KEEP_DAYS)},
        ): selector({"number": {"min": 1, "max": 36500, "mode": "box"}}),
    }


def _as_option(value: int | str | None) -> str | None:
    """A stored number as the string its select selector deals in."""
    return None if _blank(value) else str(value)


def _nth_option(value: int | str | None) -> str | None:
    """A stored nth as the option the dropdown carries it under.

    Every other one is its own number; NTH_LAST is "last", because an
    option's value doubles as its translation key and hassfest rejects one
    starting with a hyphen (see NTH_LAST_OPTION).
    """
    if _blank(value):
        return None
    # Already the option: a form shown again after an error is filled from
    # what was submitted, which is the dropdown's own word and not a number.
    if value == NTH_LAST_OPTION:
        return NTH_LAST_OPTION
    return NTH_LAST_OPTION if int(value) == NTH_LAST else str(value)


def _nth_stored(value: int | str | None) -> int | None:
    """The other direction: what the dropdown submitted, as it is stored.

    The number is what the config, the CSV column and the sensor attribute
    have always held, so the word never travels past this point.
    """
    if _blank(value):
        return None
    return NTH_LAST if value == NTH_LAST_OPTION else int(value)


def _blank(value) -> bool:
    """Empty as the frontend means it.

    An emptied optional field is left out of the submitted payload
    altogether, so it arrives as None; an empty string means the same
    thing here. Written out rather than leaning on falsiness, because
    "0" is Monday and 0 is a real weekday.
    """
    return value is None or value == ""


def _year_field(defaults: dict, group: str) -> dict:
    """The year, required where it is the event's whole identity.

    A one-time event is a single exact date, so there is no "unknown year"
    to leave empty and the field is required - which is also what puts the
    asterisk on it, where the label used to have to say so in words.

    It needs a default for that: a required number field with nothing in it
    opens on the selector's own minimum, and a form offering to create an
    event in the year 1 is worse than one that guesses. This year is the
    guess, since a one-time event is something being counted down to - and
    an existing event's own year, which arrives as the suggested value,
    wins over it.
    """
    number = selector({"number": {"min": 1, "max": 9999, "mode": "box"}})
    if group == GROUP_ONE_TIME:
        return {
            vol.Required(
                CONF_YEAR,
                default=date.today().year,
                description={"suggested_value": defaults.get(CONF_YEAR)},
            ): number
        }
    return {
        vol.Optional(
            CONF_YEAR,
            description={"suggested_value": defaults.get(CONF_YEAR)},
        ): number
    }


def _end_date_field(defaults: dict, group: str) -> dict:
    """The last day of a multi-day event - one-time events only.

    See CONF_END_DATE: every other shape repeats every year, so an end date
    in one particular year has no meaning for it. A native date picker
    here, unlike the split day/month/year above: an end date is always
    fully known and always near, so none of the reasons for the split
    fields apply.
    """
    if group != GROUP_ONE_TIME:
        return {}
    return {
        vol.Optional(
            CONF_END_DATE,
            description={"suggested_value": defaults.get(CONF_END_DATE)},
        ): selector({"date": {}})
    }


def _event_schema(
    defaults: dict | None, *, group: str, known_type: str | None = None
) -> vol.Schema:
    """The form for one shape of event (see EVENT_TYPE_GROUPS in const.py).

    Each shape gets only the fields that can apply to it: the year is
    required and an end date offered on a one-time event, a recurrence
    rule offered on a custom one, and neither appears on the seven yearly
    types. A config-flow form cannot show a field conditionally on another
    field in the same form - and the type is another field - so the shape
    is settled before this is built, on the menu the add flow opens with
    or by what the event being edited already is.
    """
    defaults = defaults or {}
    types = EVENT_TYPE_GROUPS[group]
    return vol.Schema(
        {
            vol.Required(CONF_EVENT_NAME, default=defaults.get(CONF_EVENT_NAME, "")): str,
            # Optional - lets a compact dashboard card show the first name
            # only (the existing "name" field/attribute, unchanged) while
            # still keeping the full name available for entry titles,
            # calendar messages, and the card's {last_name}/{full_name}
            # placeholders. Never offered for TYPE_HOLIDAY - that type never
            # reaches this schema at all (see EVENT_TYPES above), holidays
            # keep the single imported name as-is. No default= - same reason
            # as CONF_YEAR below: the frontend omits an emptied optional
            # field from the submitted payload, so a schema default= would
            # make voluptuous silently refill it with the old stored value,
            # making it impossible to actually clear a last name once set.
            vol.Optional(
                CONF_LAST_NAME,
                description={"suggested_value": defaults.get(CONF_LAST_NAME)},
            ): str,
            **_person_field(defaults, group),
            vol.Required(
                CONF_EVENT_TYPE, default=defaults.get(CONF_EVENT_TYPE, types[0])
            ): _event_type_selector(types),
            vol.Required(
                CONF_DAY, default=defaults.get(CONF_DAY, 1)
            ): selector({"number": {"min": 1, "max": 31, "mode": "box"}}),
            # The month selector's options are strings ("1".."12", translated
            # labels via translation_key), so the submitted value needs
            # coercing back to int before storage.
            vol.Required(
                CONF_MONTH, default=str(defaults.get(CONF_MONTH, 1))
            ): _month_selector(),
            # Day, month, and year are separate fields instead of a native
            # date picker on purpose: reaching a birth year like 1970 in the
            # picker means clicking back month by month, while a plain number
            # field is one keystroke. Leaving the year empty means "unknown"
            # and hides the occurrence-number attribute - no separate
            # checkbox needed. No default= either, otherwise clearing the
            # field on reconfigure would silently restore the stored year
            # (the frontend omits empty optional fields from the payload and
            # voluptuous would re-fill them from the schema default).
            #
            # Required on a one-time event, which is a single exact date and
            # has no "unknown year" to leave empty - so the frontend's own
            # asterisk says so, where the label used to have to.
            **_year_field(defaults, group),
            **_end_date_field(defaults, group),
            **_time_fields(defaults, group),
            **_keep_fields(defaults, group),
            **(_interval_fields(defaults) if group == GROUP_CUSTOM else {}),
            **(_rule_fields(defaults) if group == GROUP_CUSTOM else {}),
            # Native icon picker (searchable MDI grid) instead of a plain
            # text field - still stores/returns a plain "mdi:..." string.
            # No default= - the same reason as the year: an emptied picker is
            # left out of the payload, and a default would put the stored
            # icon straight back, so an icon once set could never be removed.
            vol.Optional(
                CONF_ICON,
                description={"suggested_value": defaults.get(CONF_ICON) or None},
            ): selector({"icon": {}}),
            vol.Optional(
                CONF_VIP, default=defaults.get(CONF_VIP, False)
            ): selector({"boolean": {}}),
            # Only the yearly shape offers it, and only the types in
            # DECEASED_TYPES keep it (see _validate_and_normalise). A form
            # cannot show a field for some of the types picked on that
            # same form, so a new event is offered it whatever it becomes;
            # an event being edited has its type already (`known_type`),
            # and there the field goes where it would be stored as False.
            **(
                {
                    vol.Optional(
                        CONF_DECEASED, default=defaults.get(CONF_DECEASED, False)
                    ): selector({"boolean": {}})
                }
                if group == GROUP_RECURRING
                and (known_type is None or known_type in DECEASED_TYPES)
                else {}
            ),
        }
    )


def _validate_and_normalise(user_input: dict) -> tuple[dict | None, dict[str, str]]:
    """Validate the submitted event, returning (data, errors)."""
    errors: dict[str, str] = {}

    name = user_input[CONF_EVENT_NAME].strip()
    if not name:
        errors["base"] = "name_required"
        return None, errors

    day = int(user_input[CONF_DAY])
    month = int(user_input[CONF_MONTH])
    year = user_input.get(CONF_YEAR)
    year = int(year) if year is not None else None

    # Unlike every other type, a one-time event (see TYPE_ONE_TIME in
    # const.py) has no "unknown year" concept - its whole point is a single,
    # exact, fixed date, so the year field that's optional for every other
    # type is mandatory here.
    if user_input[CONF_EVENT_TYPE] == TYPE_ONE_TIME and year is None:
        errors[CONF_YEAR] = "year_required"
        return None, errors

    # Validate against the given year when known (so Feb 29 in a non-leap
    # year is rejected as the impossible date it is), or against a leap year
    # when unknown (so a yearless Feb 29 stays allowed).
    try:
        date(year if year is not None else 2000, month, day)
    except ValueError:
        errors[CONF_DAY] = "invalid_date"
        return None, errors

    # An end date turns a one-time event into a multi-day one (see
    # CONF_END_DATE). Every other type repeats every year, so an end date in
    # one particular year has no meaning for it - rejected rather than
    # silently dropped, so nobody sets one on a birthday and waits for
    # something to happen. No form can produce this any more, only a CSV
    # row could - and _parse_csv_rows catches that first, with the line
    # number - but this is the one place event data is written, so it
    # states the rule rather than trusting every caller to have.
    end_date = (user_input.get(CONF_END_DATE) or "").strip() or None
    if end_date is not None:
        if user_input[CONF_EVENT_TYPE] != TYPE_ONE_TIME:
            errors[CONF_END_DATE] = "end_date_one_time_only"
            return None, errors
        parsed_end = parse_iso_date(end_date)
        if parsed_end is None:
            errors[CONF_END_DATE] = "invalid_date"
            return None, errors
        if parsed_end <= date(year, month, day):
            errors[CONF_END_DATE] = "end_date_before_start"
            return None, errors
        end_date = parsed_end.isoformat()

    # A recurrence rule (see CONF_WEEKDAY in const.py), which reaches this
    # from the rule step below - both halves of one, or neither. Half a
    # rule is not a rule, and applying the half that was given would put
    # the event on a date nobody chose.
    nth = user_input.get(CONF_NTH)
    weekday = user_input.get(CONF_WEEKDAY)
    if _blank(nth) != _blank(weekday):
        errors[CONF_WEEKDAY if _blank(weekday) else CONF_NTH] = "rule_needs_both"
        return None, errors

    # Every other type is one particular person's own date, which happened
    # on the day it happened - so a rule there is dropped rather than
    # refused, unlike the end date above: an event whose type says it has
    # no rule and whose stored data carries one should come out of here
    # without one, not fail to save. Reachable only through an entry
    # written by an older version, or by a hand-built import row.
    if user_input[CONF_EVENT_TYPE] != TYPE_CUSTOM:
        nth = weekday = None

    # A repeat interval (see CONF_INTERVAL in const.py): both halves or
    # neither, a year to count from, and never alongside a rule - the two
    # describe different shapes of recurrence. Dropped rather than refused
    # on a type that is not custom, like the rule above.
    interval = user_input.get(CONF_INTERVAL)
    interval_unit = user_input.get(CONF_INTERVAL_UNIT)
    if _blank(interval) != _blank(interval_unit):
        errors[CONF_INTERVAL_UNIT if _blank(interval_unit) else CONF_INTERVAL] = "interval_needs_both"
        return None, errors
    if user_input[CONF_EVENT_TYPE] != TYPE_CUSTOM:
        interval = interval_unit = None
    if not _blank(interval):
        if year is None:
            errors[CONF_INTERVAL] = "interval_needs_year"
            return None, errors
        if not _blank(nth):
            errors[CONF_INTERVAL] = "interval_no_rule"
            return None, errors
        interval = int(interval)

    # A time of day (see CONF_TIME): one-time events only, dropped elsewhere
    # like the rule. An end time needs a start to be after, and on a
    # single-day event it has to be after it - on a multi-day one it sits
    # on the last day, so any time of that day is fine.
    time_value = time_text(user_input.get(CONF_TIME))
    end_time_value = time_text(user_input.get(CONF_END_TIME))
    if user_input[CONF_EVENT_TYPE] != TYPE_ONE_TIME:
        time_value = end_time_value = None
    elif end_time_value is not None:
        if time_value is None:
            errors[CONF_END_TIME] = "end_time_needs_time"
            return None, errors
        if end_date is None and end_time_value <= time_value:
            errors[CONF_END_TIME] = "end_time_before_start"
            return None, errors

    person = (user_input.get(CONF_PERSON) or "").strip() or None
    if EVENT_TYPE_GROUP.get(user_input[CONF_EVENT_TYPE]) != GROUP_RECURRING:
        person = None

    # Kept after its date (see CONF_KEEP_AFTER): one-time events only,
    # dropped elsewhere - nothing else is ever removed on its own. The
    # number of days is stored whatever the switch says and only read while
    # it is on, so switching it off and on again does not lose it.
    keep_after = bool(user_input.get(CONF_KEEP_AFTER, False))
    keep_days = user_input.get(CONF_KEEP_DAYS)
    keep_days = None if _blank(keep_days) else int(keep_days)
    if user_input[CONF_EVENT_TYPE] != TYPE_ONE_TIME:
        keep_after, keep_days = False, None

    data = {
        CONF_EVENT_NAME: name,
        CONF_LAST_NAME: user_input.get(CONF_LAST_NAME, "").strip(),
        CONF_EVENT_TYPE: user_input[CONF_EVENT_TYPE],
        CONF_DAY: day,
        CONF_MONTH: month,
        CONF_YEAR: year,
        CONF_ICON: (user_input.get(CONF_ICON) or "").strip(),
        CONF_VIP: bool(user_input.get(CONF_VIP, False)),
        CONF_DECEASED: bool(user_input.get(CONF_DECEASED, False))
        and user_input[CONF_EVENT_TYPE] in DECEASED_TYPES,
        # Always written, None included: reconfiguring a multi-day event back
        # to a single day has to actually clear the stored end date, which a
        # "only set it when present" would silently fail to do.
        CONF_END_DATE: end_date,
        # The same reasoning: clearing a rule has to actually clear it, and
        # the day/month the event still carries is what it goes back to.
        CONF_NTH: _nth_stored(nth),
        CONF_WEEKDAY: None if _blank(weekday) else int(weekday),
        # The same again for the three that came later: always written, so
        # clearing one really clears it.
        CONF_PERSON: person,
        CONF_INTERVAL: interval if not _blank(interval) else None,
        CONF_INTERVAL_UNIT: interval_unit if not _blank(interval) else None,
        CONF_TIME: time_value,
        CONF_END_TIME: end_time_value,
        CONF_KEEP_AFTER: keep_after,
        CONF_KEEP_DAYS: keep_days,
    }
    return data, errors


_CSV_TYPE_LOOKUP = {event_type: event_type for event_type in EVENT_TYPES}


def _csv_schema() -> vol.Schema:
    return vol.Schema({vol.Required("csv_file"): selector({"file": {"accept": ".csv"}})})


_CSV_TRUE_VALUES = {"1", "true", "yes", "y", "x"}

# What a spreadsheet may put between the cells besides a comma: a semicolon
# wherever the comma is the decimal mark, and a tab.
_CSV_DELIMITERS = (",", ";", "\t")


def _csv_reader(text: str) -> csv.DictReader:
    """A reader for one of our CSV files, whatever separates its cells.

    Decided on the header row, whose cells are plain column names: whichever
    of the candidates it holds most of is the separator. A file saved by a
    spreadsheet set to German or French uses semicolons, and read with commas
    its whole header is one unknown column.
    """
    header = next((line for line in text.splitlines() if line.strip()), "")
    delimiter = max(_CSV_DELIMITERS, key=header.count)
    return csv.DictReader(io.StringIO(text), delimiter=delimiter)


def _csv_cells(raw: dict) -> dict[str, str]:
    """One row as {column: text}, lower-cased and trimmed.

    A row with more cells than the header has columns keeps the surplus in a
    list under the key None, and one with fewer has None for the missing
    ones. Neither is a reason to give the row up, let alone the file: what
    has no column is dropped and what is missing reads as empty.
    """
    return {
        key.strip().lower(): (value or "").strip() if isinstance(value, str) or value is None else ""
        for key, value in raw.items()
        if isinstance(key, str)
    }


def _parse_csv_rows(text: str) -> tuple[list[dict], list[str]]:
    """Parse CSV text into validated event data dicts, plus per-line errors.

    Columns: name, type, day, month, year (optional), icon (optional),
    vip (optional), last_name (optional), end_date (optional), and nth +
    weekday (optional, both together, and on custom rows only - see
    CONF_WEEKDAY in const.py). `type` must be one of the internal English
    keys (e.g. "birthday"), case-insensitively - translated labels are
    deliberately not accepted, so the same file works regardless of the
    server's language. `vip` accepts 1/true/yes/y/x (case-insensitive);
    anything else (including a missing column) means not VIP. `last_name`
    is never applied to holiday-type rows in practice, since holidays are
    never CSV-imported (see EVENT_TYPES) - not worth rejecting the column
    if present, just meaningless for those rows.
    """
    reader = _csv_reader(text)
    if not reader.fieldnames:
        return [], ["file has no header row"]

    fields = {f.strip().lower() for f in reader.fieldnames if isinstance(f, str)}
    if not _CSV_REQUIRED_COLUMNS.issubset(fields):
        missing = ", ".join(sorted(_CSV_REQUIRED_COLUMNS - fields))
        return [], [f"missing required column(s): {missing}"]

    rows: list[dict] = []
    errors: list[str] = []
    for line_no, raw in enumerate(reader, start=2):  # line 1 is the header
        row = _csv_cells(raw)

        name = row.get("name", "")
        event_type = _CSV_TYPE_LOOKUP.get(row.get("type", "").lower())
        if not name or event_type is None:
            errors.append(f"line {line_no}: missing name or unknown type '{row.get('type', '')}'")
            continue

        year_raw = row.get("year", "")
        icon_raw = row.get("icon", "")
        # A row that omits the trailing comma for an empty "year" (e.g.
        # "Anna,birthday,1,1,mdi:cake" instead of "Anna,birthday,1,1,,mdi:cake")
        # shifts the icon value left into the year column. Since a real year
        # is always numeric and an icon never is, recover from this common
        # mistake instead of just rejecting the row.
        if year_raw and not year_raw.isdigit() and not icon_raw:
            icon_raw = year_raw
            year_raw = ""

        try:
            day = int(row["day"])
            month = int(row["month"])
            year = int(year_raw) if year_raw else None
            date(year or 2000, month, day)
        except (KeyError, ValueError):
            errors.append(f"line {line_no}: invalid day/month/year")
            continue

        # Same "year is mandatory" rule as the manual add-event form - see
        # _validate_and_normalise.
        if event_type == TYPE_ONE_TIME and year is None:
            errors.append(f"line {line_no}: one-time events require a year")
            continue

        # Optional column, absent from any CSV written before multi-day
        # events existed - see CONF_END_DATE, and _validate_and_normalise for
        # the same rules stated once for the manual form.
        end_date = row.get("end_date", "")
        if end_date:
            parsed_end = parse_iso_date(end_date)
            if event_type != TYPE_ONE_TIME:
                errors.append(f"line {line_no}: end_date is for one-time events only")
                continue
            if parsed_end is None or parsed_end <= date(year, month, day):
                errors.append(f"line {line_no}: end_date must be a date after the start")
                continue
            end_date = parsed_end.isoformat()

        # Optional columns, absent from any CSV written before recurrence
        # rules existed - see CONF_WEEKDAY in const.py, and
        # _validate_and_normalise, which states the same two rules once for
        # the form. Restated here rather than shared, so a bad row names its
        # own line number the way every other check in this loop does.
        nth = row.get("nth", "")
        weekday = row.get("weekday", "")
        if bool(nth) != bool(weekday):
            errors.append(f"line {line_no}: nth and weekday go together")
            continue
        if nth:
            if event_type != TYPE_CUSTOM:
                errors.append(f"line {line_no}: nth/weekday are for custom events only")
                continue
            if nth not in NTH_CSV_VALUES or weekday not in WEEKDAY_OPTIONS:
                errors.append(
                    f"line {line_no}: nth must be 1-4 or -1, weekday 0 (Monday) to 6"
                )
                continue

        # The repeat interval, the time of day and the person - the same
        # rules as the form (see _validate_and_normalise), each naming its
        # own line. Every one an optional column, absent from any CSV
        # written before it existed.
        interval = row.get("interval", "")
        interval_unit = row.get("interval_unit", "").lower()
        if bool(interval) != bool(interval_unit):
            errors.append(f"line {line_no}: interval and interval_unit go together")
            continue
        if interval:
            if event_type != TYPE_CUSTOM:
                errors.append(f"line {line_no}: interval is for custom events only")
                continue
            if not interval.isdigit() or int(interval) < 1 or interval_unit not in INTERVAL_UNIT_OPTIONS:
                errors.append(f"line {line_no}: interval must be a whole number, interval_unit months or years")
                continue
            if year is None:
                errors.append(f"line {line_no}: an interval needs a year to count from")
                continue
            if nth:
                errors.append(f"line {line_no}: interval and nth/weekday cannot be combined")
                continue
        time_value = time_text(row.get("time", ""))
        end_time_value = time_text(row.get("end_time", ""))
        if row.get("time", "") and time_value is None or row.get("end_time", "") and end_time_value is None:
            errors.append(f"line {line_no}: time and end_time must be HH:MM")
            continue
        if time_value is not None or end_time_value is not None:
            if event_type != TYPE_ONE_TIME:
                errors.append(f"line {line_no}: time and end_time are for one-time events only")
                continue
            if end_time_value is not None and time_value is None:
                errors.append(f"line {line_no}: end_time needs a time")
                continue
            if end_time_value is not None and not end_date and end_time_value <= time_value:
                errors.append(f"line {line_no}: end_time must be after time")
                continue
        # Kept after its date, and for how many days (see CONF_KEEP_AFTER) -
        # optional columns again, and one-time rows only.
        keep_after = row.get("keep_after", "").lower() in _CSV_TRUE_VALUES
        keep_days = row.get("keep_days", "")
        if keep_after or keep_days:
            if event_type != TYPE_ONE_TIME:
                errors.append(f"line {line_no}: keep_after and keep_days are for one-time events only")
                continue
            if keep_days and (not keep_days.isdigit() or int(keep_days) < 1):
                errors.append(f"line {line_no}: keep_days must be a whole number of days, 1 or more")
                continue
        person = row.get("person", "") or None
        if person and not person.startswith("person."):
            errors.append(f"line {line_no}: person must be a person.* entity id")
            continue
        if person and EVENT_TYPE_GROUP.get(event_type) != GROUP_RECURRING:
            errors.append(f"line {line_no}: person is for the yearly types only")
            continue

        rows.append(
            {
                CONF_EVENT_NAME: name,
                CONF_LAST_NAME: row.get("last_name", ""),
                CONF_EVENT_TYPE: event_type,
                CONF_DAY: day,
                CONF_MONTH: month,
                CONF_YEAR: year,
                CONF_ICON: icon_raw,
                CONF_VIP: row.get("vip", "").lower() in _CSV_TRUE_VALUES,
                CONF_DECEASED: row.get("deceased", "").lower() in _CSV_TRUE_VALUES
                and event_type in DECEASED_TYPES,
                CONF_END_DATE: end_date or None,
                CONF_NTH: int(nth) if nth else None,
                CONF_WEEKDAY: int(weekday) if nth else None,
                CONF_PERSON: person,
                CONF_INTERVAL: int(interval) if interval else None,
                CONF_INTERVAL_UNIT: interval_unit if interval else None,
                CONF_TIME: time_value,
                CONF_END_TIME: end_time_value,
                CONF_KEEP_AFTER: keep_after,
                CONF_KEEP_DAYS: int(keep_days) if keep_days else None,
            }
        )
    return rows, errors


def _parse_uploaded_csv(hass: HomeAssistant, uploaded_file_id: str) -> tuple[list[dict], list[str]]:
    with process_uploaded_file(hass, uploaded_file_id) as file_path:
        text = file_path.read_text(encoding="utf-8-sig")
    return _parse_csv_rows(text)


def _read_uploaded_text(hass: HomeAssistant, uploaded_file_id: str) -> str:
    """The raw text of an uploaded file - for callers that parse it
    themselves rather than through _parse_csv_rows (see
    async_step_import_translations, whose columns are entirely different).
    """
    with process_uploaded_file(hass, uploaded_file_id) as file_path:
        return file_path.read_text(encoding="utf-8-sig")


# Anything at or below Google's own "unknown birth year" sentinel (1604) is
# treated as no year at all, matching this integration's existing convention
# of an absent year meaning "unknown" (see CONF_YEAR in const.py). Shared by
# both the ICS and vCard parsers.
_UNKNOWN_YEAR_THRESHOLD = 1605

# Best-effort strip of a common "<Name>'s Birthday"-style phrase so the
# remainder is (usually) just the contact's name - not exhaustive across every
# language a source calendar might use. Whatever's left over is still fully
# editable in the review step, so an imperfect match here is never fatal.
_ICS_NAME_PATTERNS = [
    re.compile(r"^(.*?)'s [Bb]irthday$"),
    re.compile(r"^(.*?)s Geburtstag$"),
    re.compile(r"^Geburtstag von (.*?)$"),
    re.compile(r"^(.*?) [Bb]irthday$"),
]


def _strip_birthday_phrase(summary: str) -> str:
    text = summary.strip()
    for pattern in _ICS_NAME_PATTERNS:
        match = pattern.match(text)
        if match:
            return match.group(1).strip()
    return text


# Matches a plausible birth year (1800-2099) surrounded by non-digits, so it
# doesn't grab a fragment of a longer number - used to pull a year out of an
# ICS event's free-text DESCRIPTION (e.g. "geb. 1985", "*1990", "DOB:
# 12.03.1988") for the optional "use description year" import setting.
_YEAR_IN_TEXT_PATTERN = re.compile(r"(?<!\d)(1[89]\d{2}|20\d{2})(?!\d)")


def _extract_year_from_text(text: str) -> int | None:
    """Best-effort: the first plausible year found anywhere in free text.
    Purely heuristic - a description mentioning an unrelated 4-digit number
    (e.g. a work anniversary "since 2015") can produce a false match, which
    is why this is opt-in and every row stays fully editable in review.
    """
    if not text:
        return None
    match = _YEAR_IN_TEXT_PATTERN.search(text)
    return int(match.group(1)) if match else None


def _split_name(name: str) -> tuple[str, str]:
    """Split "Anna Maria Miller" into ("Anna Maria", "Miller") - split on the
    last space, since that's the only heuristic that works without knowing the
    actual number of given names. No space at all means "first name only".
    """
    name = name.strip()
    if " " not in name:
        return name, ""
    first, _sep, last = name.rpartition(" ")
    return first.strip(), last.strip()


def _parse_ics_bytes(data: bytes) -> tuple[list[dict], list[str]]:
    """Parse ICS bytes into candidate rows for the review step, plus a list of
    human-readable skip reasons for entries deliberately left out (a timed
    event, a recurrence override, or an unparseable date) - mirrors
    _parse_csv_rows' (rows, errors) shape.

    Only all-day VEVENTs are candidates - birthdays are never timed, so a real
    time component means this isn't a birthday-style entry. Only the master
    VEVENT per UID is used; RECURRENCE-ID override instances are skipped
    (accepted limitation - good enough for a yearly-recurring birthday).
    """
    try:
        calendar = Calendar.from_ical(data)
    except ValueError as err:
        return [], [f"could not parse calendar: {err}"]

    rows: list[dict] = []
    errors: list[str] = []
    seen_uids: set[str] = set()

    for component in calendar.walk("VEVENT"):
        uid = str(component.get("uid", ""))
        summary = str(component.get("summary", "")).strip()
        label = summary or uid or "(unnamed event)"

        if component.get("recurrence-id") is not None:
            errors.append(f"{label}: skipped recurrence override")
            continue
        if uid and uid in seen_uids:
            errors.append(f"{label}: skipped duplicate UID")
            continue

        dtstart = component.get("dtstart")
        value = dtstart.dt if dtstart is not None else None
        if isinstance(value, datetime):
            errors.append(f"{label}: skipped timed (non-all-day) event")
            continue
        if not isinstance(value, date):
            errors.append(f"{label}: missing or unparseable start date")
            continue

        if uid:
            seen_uids.add(uid)

        first_name, last_name = _split_name(_strip_birthday_phrase(summary))
        if not first_name and not last_name:
            errors.append(f"{label}: skipped - no name")
            continue

        year = value.year if value.year >= _UNKNOWN_YEAR_THRESHOLD else None
        description = str(component.get("description", "")).strip()

        rows.append(
            {
                "uid": uid,
                "summary": summary,
                "day": value.day,
                "month": value.month,
                "year": year,
                "first_name": first_name,
                "last_name": last_name,
                # Preserved separately from "year" (the currently-effective
                # value, editable in review) so the "use description year"
                # import setting can be toggled on and off without losing
                # either candidate - see async_step_import_options.
                "dtstart_year": year,
                "description_year": _extract_year_from_text(description),
            }
        )

    return rows, errors


def _parse_uploaded_ics(hass: HomeAssistant, uploaded_file_id: str) -> tuple[list[dict], list[str]]:
    with process_uploaded_file(hass, uploaded_file_id) as file_path:
        data = file_path.read_bytes()
    return _parse_ics_bytes(data)


def _ics_schema() -> vol.Schema:
    return vol.Schema({vol.Required("ics_file"): selector({"file": {"accept": ".ics"}})})


def _parse_vcard_bday(raw: str) -> tuple[int, int, int | None] | None:
    """"YYYY-MM-DD"/"YYYYMMDD" -> a full date. "--MM-DD"/"--MMDD" - vCard's
    own defined "year unknown" form, RFC 6474 - -> (day, month, None), no
    guessing needed unlike ICS. Also treats a suspiciously old year as
    unknown, same threshold as the ICS import, for messy real-world exports.
    """
    digits = raw.split("T", 1)[0].replace("-", "").strip()
    try:
        if len(digits) == 8:
            year, month, day = int(digits[0:4]), int(digits[4:6]), int(digits[6:8])
            date(year, month, day)
            return day, month, (year if year >= _UNKNOWN_YEAR_THRESHOLD else None)
        if len(digits) == 4:
            month, day = int(digits[0:2]), int(digits[2:4])
            date(2000, month, day)
            return day, month, None
    except (ValueError, IndexError):
        return None
    return None


def _vcard_text(value) -> str:
    """One component of a vCard's structured name as text.

    A component holding a comma is a list of values - "N:Miller;Anna,Maria"
    is two given names - and the parser hands exactly that over: a list
    where every other card has a string. Joined with a space, which is how
    the names are written out; taken for a string, it stopped the import of
    the whole file.
    """
    if isinstance(value, (list, tuple)):
        return " ".join(str(part).strip() for part in value if str(part).strip())
    return str(value or "").strip()


def _vcard_name_parts(vcard, fn: str) -> tuple[str, str]:
    """Prefer the structured N property (Family;Given;Additional;...) - a
    real split, not a guess. Falls back to splitting FN on the last space
    (_split_name, also used for ICS) only when N is absent or empty.
    """
    if hasattr(vcard, "n"):
        name = vcard.n.value
        given = " ".join(
            part for part in (_vcard_text(name.given), _vcard_text(name.additional)) if part
        )
        family = _vcard_text(name.family)
        if given or family:
            return given, family
    return _split_name(fn)


def _parse_vcard_bytes(data: bytes) -> tuple[list[dict], list[str]]:
    """Mirrors _parse_ics_bytes' (rows, errors) shape exactly, so the shared
    options/review/finalize pipeline needs no source-specific branching.
    """
    try:
        text = data.decode("utf-8-sig")
        components = list(vobject.readComponents(text, ignoreUnreadable=True))
    except Exception as err:  # vobject has no single documented exception type
        return [], [f"could not parse vCard file: {err}"]

    rows: list[dict] = []
    errors: list[str] = []
    seen: set[str] = set()

    for vcard in components:
        if getattr(vcard, "name", "").upper() != "VCARD":
            continue
        fn = str(vcard.fn.value).strip() if hasattr(vcard, "fn") else ""
        uid = str(vcard.uid.value).strip() if hasattr(vcard, "uid") else ""
        label = fn or uid or "(unnamed contact)"

        key = uid or fn
        if key and key in seen:
            errors.append(f"{label}: skipped duplicate entry")
            continue
        if not hasattr(vcard, "bday"):
            errors.append(f"{label}: no birthday set")
            continue

        parsed = _parse_vcard_bday(str(vcard.bday.value).strip())
        if parsed is None:
            errors.append(f"{label}: unparseable birthday ({vcard.bday.value!r})")
            continue

        first_name, last_name = _vcard_name_parts(vcard, fn)
        if not first_name and not last_name:
            errors.append(f"{label}: skipped - no name")
            continue

        if key:
            seen.add(key)

        day, month, year = parsed

        rows.append(
            {
                "uid": uid,
                "summary": fn or f"{first_name} {last_name}".strip(),
                "day": day,
                "month": month,
                "year": year,
                "first_name": first_name,
                "last_name": last_name,
            }
        )

    return rows, errors


def _parse_uploaded_vcard(hass: HomeAssistant, uploaded_file_id: str) -> tuple[list[dict], list[str]]:
    with process_uploaded_file(hass, uploaded_file_id) as file_path:
        data = file_path.read_bytes()
    return _parse_vcard_bytes(data)


def _vcard_schema() -> vol.Schema:
    return vol.Schema({vol.Required("vcard_file"): selector({"file": {"accept": ".vcf"}})})


# Apple wraps its own built-in date/label choices as "_$!<Anniversary>!$_" -
# a convention only Contacts.app itself is meant to interpret. Anything typed
# in by hand as a custom label is already plain text and passes through
# unchanged.
_APPLE_LABEL_PATTERN = re.compile(r"^_\$!<(.+)>!\$_$")


def _clean_vcard_label(raw: str) -> str:
    match = _APPLE_LABEL_PATTERN.match(raw.strip())
    return match.group(1) if match else raw.strip()


def _default_type_for_label(label: str) -> str:
    """Best-effort default for the per-row event type selector - always
    editable in review, so a wrong guess here is never fatal."""
    return TYPE_WEDDING_ANNIVERSARY if "annivers" in label.casefold() else TYPE_CUSTOM


def _extract_vcard_other_dates(vcard) -> list[tuple[str, str]]:
    """(raw_date_value, cleaned_label) pairs for every date on this contact
    except BDAY: the standard vCard 4.0 ANNIVERSARY property, plus each
    Apple/Google "custom date" - an item<N>.X-ABDATE grouped with its own
    item<N>.X-ABLABEL, matched up via vobject's shared .group attribute.
    """
    results: list[tuple[str, str]] = []
    if hasattr(vcard, "anniversary"):
        results.append((str(vcard.anniversary.value).strip(), "Anniversary"))

    labels_by_group = {
        child.group: str(child.value).strip()
        for child in vcard.getChildren()
        if child.name == "X-ABLABEL" and child.group
    }
    for child in vcard.getChildren():
        if child.name == "X-ABDATE" and child.group:
            label = _clean_vcard_label(labels_by_group.get(child.group, "Other"))
            results.append((str(child.value).strip(), label))
    return results


def _parse_vcard_other_dates_bytes(data: bytes) -> tuple[list[dict], list[str]]:
    """Mirrors _parse_vcard_bytes' (rows, errors) shape, but yields zero or
    more rows per contact - one per detected non-birthday date - each
    carrying its own suggested "event_type" (see _default_type_for_label),
    edited per-row in review instead of one type for the whole batch (unlike
    every other import row shape, which shares a single batch-wide type).
    """
    try:
        text = data.decode("utf-8-sig")
        components = list(vobject.readComponents(text, ignoreUnreadable=True))
    except Exception as err:  # vobject has no single documented exception type
        return [], [f"could not parse vCard file: {err}"]

    rows: list[dict] = []
    errors: list[str] = []
    seen: set[str] = set()

    for vcard in components:
        if getattr(vcard, "name", "").upper() != "VCARD":
            continue
        fn = str(vcard.fn.value).strip() if hasattr(vcard, "fn") else ""
        uid = str(vcard.uid.value).strip() if hasattr(vcard, "uid") else ""
        label = fn or uid or "(unnamed contact)"
        contact_key = uid or fn

        first_name, last_name = _vcard_name_parts(vcard, fn)

        for raw_value, detected_label in _extract_vcard_other_dates(vcard):
            # Keyed on the contact plus the specific date, not just the
            # contact - a single vCard legitimately contributes several rows
            # here (e.g. ANNIVERSARY and two X-ABDATE entries), which must
            # not be treated as duplicates of each other. A genuinely
            # repeated vCard block (same contact twice in the file) still
            # collapses, since it produces the same (contact, label) keys.
            dedup_key = f"{contact_key}:{detected_label}" if contact_key else None
            if dedup_key and dedup_key in seen:
                errors.append(f"{label} ({detected_label}): skipped duplicate entry")
                continue

            parsed = _parse_vcard_bday(raw_value)
            if parsed is None:
                errors.append(f"{label} ({detected_label}): unparseable date ({raw_value!r})")
                continue

            if not first_name and not last_name:
                errors.append(f"{label} ({detected_label}): skipped - no name")
                continue

            if dedup_key:
                seen.add(dedup_key)

            day, month, year = parsed
            rows.append(
                {
                    "uid": uid,
                    "summary": fn or f"{first_name} {last_name}".strip(),
                    "day": day,
                    "month": month,
                    "year": year,
                    "first_name": first_name,
                    "last_name": last_name,
                    "detected_label": detected_label,
                    "event_type": _default_type_for_label(detected_label),
                }
            )

    return rows, errors


def _parse_uploaded_vcard_other_dates(
    hass: HomeAssistant, uploaded_file_id: str
) -> tuple[list[dict], list[str]]:
    with process_uploaded_file(hass, uploaded_file_id) as file_path:
        data = file_path.read_bytes()
    return _parse_vcard_other_dates_bytes(data)


def _import_options_schema(
    defaults: dict | None = None,
    *,
    include_description_year: bool = False,
    include_event_type: bool = True,
) -> vol.Schema:
    defaults = defaults or {}
    schema_dict: dict = {
        vol.Optional(
            "swap_names", default=defaults.get("swap_names", False)
        ): selector({"boolean": {}}),
    }
    if include_description_year:
        # ICS-only - vCard rows never carry a "description_year" candidate,
        # so this field is omitted from the schema entirely for that source
        # rather than shown as a no-op.
        schema_dict[
            vol.Optional(
                "use_description_year",
                default=defaults.get("use_description_year", False),
            )
        ] = selector({"boolean": {}})
    if include_event_type:
        # Omitted when every row picks its own type in review instead (the
        # vCard "other dates" branch) - a single batch-wide type wouldn't
        # apply there.
        schema_dict[
            vol.Required(CONF_EVENT_TYPE, default=defaults.get(CONF_EVENT_TYPE, TYPE_BIRTHDAY))
        ] = _event_type_selector(_IMPORT_EVENT_TYPES)
    return vol.Schema(schema_dict)


# How many entries the review step shows per page - reusing the same step_id
# repeatedly with an incrementing self._import_review_page instead of
# rendering every parsed entry (potentially a whole contacts list) in one
# unbounded form. Shared by both the ICS and vCard import wizards.
_IMPORT_REVIEW_PAGE_SIZE = 20


def _find_import_duplicate(
    hass: HomeAssistant, event_type: str, day: int, month: int, first_name: str, last_name: str
) -> ConfigEntry | None:
    """Look for an existing (non-hub) entry of the same type that's probably
    the same person as the proposed row - two tiers, first match wins:

    1. Same day/month, and the combined name overlaps (substring either
       direction, not equality - deliberately looser than _import_unique_id's
       exact match, so it also catches e.g. an existing "Anna" matching a new
       "Anna Miller" on the same day, a case the exact dedup would treat as
       unrelated and create as a genuine new entry).
    2. Regardless of day/month, an exact (case-insensitive) full-name match -
       catches the same person under a different date (a source calendar
       error, a corrected birth year changing nothing else, two imports
       disagreeing on the date), which tier 1 alone would silently miss and
       create as an unrelated duplicate entry.
    """
    new_full = f"{first_name} {last_name}".strip().casefold()
    if not new_full:
        return None
    exact_name_match: ConfigEntry | None = None
    for entry in hass.config_entries.async_entries(DOMAIN):
        data = entry.data
        if data.get(CONF_HUB) or data.get(CONF_EVENT_TYPE) != event_type:
            continue
        existing_full = full_name(data).casefold()
        if not existing_full:
            continue
        if data.get(CONF_DAY) == day and data.get(CONF_MONTH) == month:
            if existing_full in new_full or new_full in existing_full:
                return entry
        elif existing_full == new_full and exact_name_match is None:
            exact_name_match = entry
    return exact_name_match


# What a calendar or contact import knows about an event - and so all that
# an update from one may change on an entry that exists (see
# AnnualsOptionsFlow.async_step_import_review).
_IMPORT_REVIEW_KEYS = (
    CONF_EVENT_NAME,
    CONF_LAST_NAME,
    CONF_EVENT_TYPE,
    CONF_DAY,
    CONF_MONTH,
    CONF_YEAR,
)


def _keep_import_source(entry: ConfigEntry, data: dict) -> None:
    """Carry an entry's import marker over to the data an edit rebuilt.

    _validate_and_normalise builds an event from the form's fields alone, and
    where an entry came from is not one of them - so correcting a name in an
    imported birthday took it out of what "Remove calendar-imported events"
    finds, without a word.
    """
    if CONF_IMPORT_SOURCE in entry.data:
        data[CONF_IMPORT_SOURCE] = entry.data[CONF_IMPORT_SOURCE]


def _ics_force_new_key(index: int, existing_full: str) -> str:
    return f'{index + 1}. Create as a new entry instead of updating "{existing_full}"'


def _import_unique_id(data: dict) -> str:
    """Stable identity for an imported event (CSV row or holiday).

    CSV rows are keyed on type + day/month + name, deliberately excluding
    year, so re-importing the same row later - e.g. a centrally maintained
    CSV synced on a schedule - matches the existing entry (see
    AnnualsConfigFlow.async_step_import) instead of creating a duplicate,
    even if that later import corrects a wrong birth year.

    Holidays are keyed on country + subdivision + category + holiday_key
    instead - re-running "Import public holidays" for the same
    country/subdivision is what needs to be idempotent there (e.g. to pick
    up a newly-legislated holiday), not correcting a typo. The observed-date
    variant (see CONF_HOLIDAY_OBSERVED) gets an extra ":observed" suffix so
    it's a distinct entry from its literal-date counterpart rather than
    updating it in place - the literal-date key deliberately stays exactly
    as it was before that field existed, so re-importing after upgrading
    still matches every already-imported holiday instead of duplicating it.

    The holiday key is compared case-insensitively, like the subdivision
    beside it and the CSV name below. The key is a holiday's name in the
    library's own default language, and the `holidays` library rewrites
    those names from time to time - sometimes changing nothing but their
    capitalisation. Measured on NL between two releases: "Eerste kerstdag"
    became "Eerste Kerstdag", and four more like it. Compared exactly,
    those stop matching the entries already imported, and the next import
    adds a second entry beside each - the same holiday twice, differing
    only in a capital letter. Entries stored under the old, exact form are
    brought over to this one at startup, once - see
    __init__._async_migrate_holiday_keys.

    Multi-day breaks (see CONF_HOLIDAY_SPAN) are keyed the same way, with a
    suffix for which block of the break and which part of it this entry
    tracks. Both suffixes are omitted for the first block's first day, which
    is deliberately the exact key a single-day holiday - and every school
    holiday imported before breaks existed - already had: re-importing then
    upgrades those entries in place, rather than leaving a stale duplicate
    behind next to the newly computed start.
    """
    if data[CONF_EVENT_TYPE] in LIBRARY_TYPES:
        subdivision_key = (data.get(CONF_SUBDIVISION) or "").casefold()
        # Without an estimate note in the country's own language, so that an
        # entry imported in a year the date was estimated and a row from a
        # year it is announced are one holiday (see dates.holiday_base). From
        # what is already known only: this runs on the event loop, and the
        # labels are looked up at start-up and by the import itself.
        holiday_key = known_holiday_base(
            data.get(CONF_COUNTRY), data.get(CONF_HOLIDAY_KEY) or ""
        ).casefold()
        base = (
            f"{data[CONF_EVENT_TYPE]}:{data[CONF_COUNTRY]}:{subdivision_key}:"
            f"{data[CONF_CATEGORY]}:{holiday_key}"
        )
        if block := int(data.get(CONF_HOLIDAY_BLOCK) or 0):
            base = f"{base}:block{block}"
        span = data.get(CONF_HOLIDAY_SPAN)
        if span == SPAN_END:
            base = f"{base}:end"
        elif span == SPAN_DAY:
            base = f"{base}:day{int(data.get(CONF_HOLIDAY_DAY) or 0)}"
        return f"{base}:observed" if data.get(CONF_HOLIDAY_OBSERVED, False) else base
    # Keyed on the first/only name alone, not full_name() - deliberately,
    # so that adding a last name to a row that was already being synced
    # without one (or correcting it) still matches and updates the same
    # entry, instead of the identity shifting and creating a duplicate.
    name_key = data[CONF_EVENT_NAME].strip().casefold()
    return f"{data[CONF_EVENT_TYPE]}:{data[CONF_DAY]:02d}{data[CONF_MONTH]:02d}:{name_key}"


def _validate_and_normalise_holiday(user_input: dict) -> tuple[dict | None, dict[str, str]]:
    """Validate one queued holiday row (see _build_holiday_rows)."""
    errors: dict[str, str] = {}
    name = (user_input.get(CONF_EVENT_NAME) or "").strip()
    country = user_input.get(CONF_COUNTRY)
    category = user_input.get(CONF_CATEGORY)
    holiday_key = user_input.get(CONF_HOLIDAY_KEY)
    if not name or not country or not category or not holiday_key:
        errors["base"] = "invalid_import_row"
        return None, errors

    data = {
        CONF_EVENT_NAME: name,
        CONF_EVENT_TYPE: (
            user_input[CONF_EVENT_TYPE]
            if user_input.get(CONF_EVENT_TYPE) in LIBRARY_TYPES
            else TYPE_HOLIDAY
        ),
        CONF_COUNTRY: country,
        CONF_SUBDIVISION: user_input.get(CONF_SUBDIVISION) or None,
        CONF_CATEGORY: category,
        CONF_LANGUAGE: user_input.get(CONF_LANGUAGE) or None,
        CONF_HOLIDAY_KEY: holiday_key,
        CONF_HOLIDAY_OBSERVED: bool(user_input.get(CONF_HOLIDAY_OBSERVED, False)),
        CONF_ICON: (user_input.get(CONF_ICON) or "").strip(),
        CONF_VIP: bool(user_input.get(CONF_VIP, False)),
    }
    # Only carried on break rows (see CONF_HOLIDAY_SPAN) - a single-day
    # holiday's data stays byte-for-byte what it was before breaks existed.
    if span := user_input.get(CONF_HOLIDAY_SPAN):
        data[CONF_HOLIDAY_SPAN] = span
        data[CONF_HOLIDAY_BLOCK] = int(user_input.get(CONF_HOLIDAY_BLOCK) or 0)
        data[CONF_HOLIDAY_SUFFIX] = user_input.get(CONF_HOLIDAY_SUFFIX) or ""
        if span == SPAN_DAY:
            data[CONF_HOLIDAY_DAY] = int(user_input.get(CONF_HOLIDAY_DAY) or 0)
    if status := user_input.get(CONF_MARKET_STATUS):
        data[CONF_MARKET_STATUS] = status
    return data, errors


def _country_class(country_code: str):
    """The `holidays` library's calendar class for this country code - its
    .subdivisions/.supported_categories/.supported_languages describe what's
    selectable for it in the "Import public holidays" step below.
    """
    return library_calendar(country_code).__class__


def _default_category(cls) -> str:
    categories = cls.supported_categories
    return "public" if "public" in categories else categories[0]


def _default_language(cls) -> str | None:
    languages = cls.supported_languages
    if not languages:
        return None
    return cls.default_language if cls.default_language in languages else languages[0]


# How many upcoming years to check when deciding whether a country/holiday
# ever has a distinct observed occurrence at all (see
# _country_supports_observed/_holiday_has_observed_variant below) - long
# enough to cover every weekday alignment a "shifted to the nearest weekday"
# rule could produce (a 7-year cycle would suffice on its own, but leap
# years drift that by a day every 4th year, so this doubles it for margin),
# short enough that checking every holiday during an import stays fast.
_OBSERVED_CHECK_YEARS = 12


@lru_cache(maxsize=64)
def _country_supports_observed(country_code: str) -> bool:
    """Whether this country's holiday data ever produces a distinct
    "(observed)"/"(estimated)" occurrence at all, in any of its categories -
    many countries have no such concept (e.g. Germany's statutory holidays
    are never shifted for falling on a weekend), in which case offering the
    "observed" import toggle would only ever create permanently-identical,
    pointless duplicate entities (see _build_holiday_rows). There's no
    simple lookup for this in the `holidays` library - checked empirically,
    the same way dates.holiday_key_from_name's suffix-stripping is itself
    just a fact about that library's output rather than something it
    documents per country.
    """
    cls = _country_class(country_code)
    this_year = date.today().year
    for category in cls.supported_categories or (_default_category(cls),):
        for year in range(this_year, this_year + _OBSERVED_CHECK_YEARS):
            calendar = _holiday_calendar(country_code, None, category, year, None)
            if any(
                part != holiday_key_from_name(part)
                for name in calendar.values()
                for part in split_holiday_names(name)
            ):
                return True
    return False


def _holiday_has_observed_variant(
    country: str, subdivision: str | None, category: str, key: str, from_year: int
) -> bool:
    """Whether this *specific* holiday ever has a distinct observed
    occurrence, checked the same way as _country_supports_observed above but
    per-key - a country can support observed shifting in general while a
    given holiday (e.g. one already fixed to a weekday, like "third Monday
    of January") never actually needs it. Used to skip creating a
    same-forever, pointless "(observed)" duplicate entity for that one
    holiday even when the user opted in to observed dates overall.
    """
    for year in range(from_year, from_year + _OBSERVED_CHECK_YEARS):
        actual = holiday_occurrence_in_year(country, subdivision, category, key, year, False)
        observed = holiday_occurrence_in_year(country, subdivision, category, key, year, True)
        if actual != observed:
            return True
    return False


@lru_cache(maxsize=512)
def _category_has_breaks(country_code: str, category: str, subdivision: str | None = None) -> bool:
    """Whether this category lists multi-day breaks rather than single days.

    True for "school" in every country that has it, and false for the
    statutory categories - but checked from the data rather than hard-coded
    on the category name, since what actually matters is the shape of the
    entries (two or more consecutive dates under one name), and nothing in
    the `holidays` library promises that only "school" is ever like that.
    """
    this_year = date.today().year
    for year in (this_year, this_year + 1):
        # Copied into a plain dict first: the library's calendar populates
        # itself lazily, so looking up the day after December 31st on the
        # calendar itself would load the next year mid-iteration (a
        # RuntimeError) - and would then also read the first day of *next*
        # year's break as adjacent to this one.
        calendar = dict(_holiday_calendar(country_code, subdivision, category, year, None))
        for occurrence, name in calendar.items():
            # Unsuffixed names only. An "(observed)" shift lands a day or two
            # from its own holiday and shares its identity key, so comparing
            # keys here would read Christmas Day plus its Boxing-Day-shifted
            # observance as a two-day break and hand every US import the
            # break options.
            if name != holiday_key_from_name(name):
                continue
            if calendar.get(occurrence + timedelta(days=1)) == name:
                return True
    return False


@lru_cache(maxsize=64)
def _country_has_breaks(country_code: str) -> bool:
    """Whether any of this country's categories lists multi-day breaks - what
    decides whether the import form offers the break options at all.
    """
    cls = _country_class(country_code)
    categories = cls.supported_categories or (_default_category(cls),)
    if any(_category_has_breaks(country_code, category) for category in categories):
        return True
    # School holidays are usually defined per region and absent from the
    # country-level calendar entirely - Germany's are set by each state and
    # exist nowhere else - so a country with subdivisions needs one of them
    # looked at as well. Whether a category lists breaks at all is a property
    # of the data rather than of any one region, so the first subdivision
    # answers for all of them; the actual rows are built per region anyway.
    first = next(iter(cls.subdivisions), None)
    if first is None:
        return False
    return any(_category_has_breaks(country_code, category, first) for category in categories)


def _holiday_options_schema(country_code: str) -> vol.Schema:
    cls = _country_class(country_code)
    fields: dict = {}
    # Actual vs. observed is only a real choice when this country's holiday
    # data ever produces a distinct observed occurrence at all - otherwise
    # "actual" is the only possible outcome anyway (see
    # _async_finish_holiday_import's include_actual default of True), so
    # asking would just be a pointless toggle with one meaningful position.
    if _country_supports_observed(country_code):
        fields[vol.Required(FORM_INCLUDE_ACTUAL, default=True)] = selector({"boolean": {}})
        fields[vol.Required(FORM_INCLUDE_OBSERVED, default=False)] = selector({"boolean": {}})
    # Which parts of a multi-day break to create entries for (see
    # CONF_HOLIDAY_SPAN) - only offered for countries that actually have such
    # breaks, which in practice means the handful with school holidays. The
    # start is on by default because it's what "summer holidays" plainly
    # means, and because it's also the entry a pre-breaks import already
    # created; the individual days are off by default because a six-week
    # summer break on its own is forty-odd entities.
    if _country_has_breaks(country_code):
        fields[vol.Required(FORM_BREAK_START, default=True)] = selector({"boolean": {}})
        fields[vol.Required(FORM_BREAK_END, default=False)] = selector({"boolean": {}})
        fields[vol.Required(FORM_BREAK_DAYS, default=False)] = selector({"boolean": {}})
    if cls.subdivisions:
        # Labelled "California (CA)" rather than a bare "CA" - a country's
        # subdivision codes are only obvious to people who already live
        # there. The stored value stays the code either way.
        aliases = cls().get_subdivision_aliases()
        # Multi-select: importing several regions of one country in one pass
        # is the case this is for, and it only became worth offering once
        # nationwide holidays stopped being duplicated per region (see
        # _build_holiday_rows).
        fields[vol.Optional(CONF_SUBDIVISION)] = selector(
            {
                "select": {
                    "options": [
                        {
                            "value": code,
                            "label": f"{aliases[code][0]} ({code})" if aliases.get(code) else code,
                        }
                        for code in cls.subdivisions
                    ],
                    "multiple": True,
                    "mode": "dropdown",
                }
            }
        )
    if len(cls.supported_categories) > 1:
        fields[vol.Required(FORM_CATEGORIES, default=[_default_category(cls)])] = selector(
            {
                "select": {
                    "options": list(cls.supported_categories),
                    "multiple": True,
                    "translation_key": "holiday_category",
                }
            }
        )
    if len(cls.supported_languages) > 1:
        fields[vol.Optional(CONF_LANGUAGE, default=_default_language(cls))] = selector(
            {"select": {"options": list(cls.supported_languages), "mode": "dropdown"}}
        )
    return vol.Schema(fields)


def _empty_category(
    country: str, subdivisions: list[str], categories: list[str], year: int
) -> tuple[str, list[str]] | None:
    """The first picked category with no holiday at all for the picked
    regions in this year, and the regions that do have some - or None when
    every category has something.

    Some categories only exist below the country: India's *Optional (women)*
    is Himachal Pradesh's alone, Germany's school holidays are per state.
    Picked without a region, such a category used to import nothing and say
    "0 queued", with no hint why. The regions come back labelled the way the
    region picker labels them ("Himachal Pradesh (HP)"), and empty when no
    region has any either - Ukraine's public holidays, suspended under
    martial law, are one. Blocking - it builds calendars - so it runs in an
    executor. The import itself only ever looks at this year (see
    _build_holiday_rows), so this does too.
    """
    cls = _country_class(country)
    for category in categories:
        if any(
            _holiday_calendar(country, subdivision, category, year, None)
            for subdivision in subdivisions or [None]
        ):
            continue
        aliases = cls().get_subdivision_aliases() if cls.subdivisions else {}
        regions = [
            f"{aliases[code][0]} ({code})" if aliases.get(code) else code
            for code in cls.subdivisions
            if code not in subdivisions and _holiday_calendar(country, code, category, year, None)
        ]
        return category, regions
    return None


def _market_categories(market: str, year: int) -> list[str]:
    """The kinds of day a stock exchange has in this year, in the library's
    order - what its import offers. A kind the market still lists but has no
    day in, such as Sydney's no-settlement days, is left out, rather than
    offered only to be refused. Blocking - it builds calendars."""
    return [
        category
        for category in _country_class(market).supported_categories
        if _holiday_calendar(market, None, category, year, None)
    ]


def _resolve_category_clashes(entries: list, rows: list[dict]) -> tuple[list[dict], list]:
    """Drop the rows a stored holiday already covers, and name the ones it loses.

    The `holidays` library files the same date under several categories at
    once, often under a different name in each - "Washington's Birthday" as
    government, "Washington and Lincoln Day" as public. Within one import
    _build_holiday_rows merges those by date; across two imports it cannot,
    because the second one does not see what the first created, and the
    identity carries the category (see _import_unique_id). So importing
    public today and government tomorrow used to leave the same holiday
    twice.

    Resolved here by the same rule, against the entries already stored:
    **public wins**. A public row supersedes any other category standing on
    its date, which is returned for the caller to remove; a row of any other
    category is dropped where public - or anything else - is already there,
    since something already speaks for that date. Same-category rows are
    left alone entirely: those are a re-import, and the unique id updates
    them in place.

    Blocking - it resolves every date involved - so it runs in an executor.
    Two genuinely different holidays from two categories falling on one date
    do collapse here, the same trade-off _build_holiday_rows already makes:
    next to how routinely one date is filed under several categories, that
    is a rare coincidence.
    """
    year = date.today().year
    stored: dict[tuple, dict[date, list]] = {}
    for entry in entries:
        if not mergeable(entry.data):
            continue
        occurrence = holiday_date(entry.data, year)
        if occurrence is None:
            continue
        stored.setdefault(merge_group(entry.data), {}).setdefault(occurrence, []).append(entry)

    keep: list[dict] = []
    superseded: list = []
    for row in rows:
        if not mergeable(row):
            keep.append(row)
            continue
        occurrence = holiday_date(row, year)
        on_that_day = stored.get(merge_group(row), {}).get(occurrence, []) if occurrence else []
        # A re-import of this very entry is an update, not a clash.
        clashing = [
            entry
            for entry in on_that_day
            if entry.data.get(CONF_CATEGORY) != row[CONF_CATEGORY]
        ]
        if not clashing:
            keep.append(row)
            continue
        losers = [e for e in clashing if outranks(row[CONF_CATEGORY], e.data.get(CONF_CATEGORY))]
        if len(losers) == len(clashing):
            # This row outranks everything standing on the date.
            keep.append(row)
            superseded.extend(losers)
        # Otherwise something already covers the date and outranks, or ties
        # with, this row - and what is already there wins a tie.

    return keep, superseded


def _build_holiday_rows(
    country: str,
    subdivision: str | None,
    categories: list[str],
    language: str | None,
    include_actual: bool = True,
    include_observed: bool = False,
    include_break_start: bool = True,
    include_break_end: bool = False,
    include_break_days: bool = False,
    span_labels: dict[str, str] | None = None,
    market_labels: dict[str, str] | None = None,
) -> list[dict]:
    """One row per distinct holiday across the given category(ies), for the
    current year.

    Some categories (school holidays, notably) list every single calendar
    day of a break under the same name, e.g. "Weihnachtsferien" on 13
    separate dates rather than one date. Those are handled separately, via
    dates.holiday_break_blocks: the run is turned back into the break it
    describes - one block per set of consecutive days, its edges widened to
    the days school is actually out - and the three `include_break_*`
    arguments choose which parts of each block become entries (its first
    day, its last day, one entry per day, in any combination). Everything
    else keeps producing exactly one row per holiday.

    Many countries/subdivisions also define the *same* holiday under more
    than one category at once (e.g. several US states list their statutory
    holidays as both "government" and "public") - often under a slightly
    *different* name per category too (e.g. "Washington's Birthday" in
    "government" vs. "Washington and Lincoln Day" in "public", or "Birthday
    of Martin Luther King, Jr." vs. "Martin Luther King Jr. Day" - confirmed
    against the `holidays` library for US/UT), so the name-derived key above
    can't recognise them as the same holiday. Selecting more than one such
    category would otherwise queue a duplicate row for the same day, which
    the unique_id dedup in AnnualsConfigFlow.async_step_import can't catch
    either, since it includes the category. So holidays are first resolved
    per category (for the multi-day collapsing above), then merged across
    every selected category *by date* - each calendar date ends up with only
    one category's rows - since the date, not the name, is what actually
    identifies "the same holiday" across categories. Within one category a
    date can hold two holidays that merely coincide this year (see
    dates.holiday_days), and those both get their row. "public" always wins that merge over
    any other category, since it's the most broadly meaningful
    classification when a date qualifies as both; a tie between two
    non-public categories keeps whichever was selected first. (Two
    genuinely-different holidays from different categories coinciding on
    the same date - rather than being the same holiday listed twice - would
    also collapse to one row here, but that's a rare coincidence next to how
    common the same-holiday-two-categories case is.)

    Keyed for identity (CONF_HOLIDAY_KEY) using the *default*-language name
    of whichever category's entry won the merge above, with any
    "(observed)"/"(estimated)" suffix stripped (see
    dates.holiday_key_from_name) - kept separate from the *display* name,
    which uses whatever language was actually requested. Both come from the
    same underlying dates so they always describe the same holiday, even
    though matching happens by date, not by name.

    `include_actual`/`include_observed` independently control whether each
    resolved holiday produces a row tracking its literal date, its
    practically-observed (weekend-shifted) date, or both as two separate
    entries - see CONF_HOLIDAY_OBSERVED and dates.holiday_occurrence_in_year.
    The observed row's name always gets " (observed)" appended to the same
    base identity, regardless of whether *this particular* import year
    happens to have a shift for it - so the label stays stable across years
    instead of depending on the accident of which year the import ran in.
    """
    year = date.today().year
    # Read in the event loop before this ran (translations aren't reachable
    # from an executor), or English when this is called directly.
    span_labels = span_labels or {SPAN_START: "start", SPAN_END: "end", SPAN_DAY: "day {day}"}
    # occurrence date -> the rows standing on it, all of one category, each
    # (category, holiday_key, display_name)
    chosen: dict[date, list[tuple[str, str, str]]] = {}
    # (category, holiday_key) -> display_name, for break categories only -
    # kept out of `chosen` because that merge is by *date*, and a break's
    # first day coinciding with a statutory holiday (Christmas Eve is the
    # obvious one) would otherwise let the single-day holiday swallow the
    # entire break.
    breaks: dict[tuple[str, str], str] = {}

    for category in categories:
        # One pair per holiday, not per date: two holidays sharing a date
        # this year are two rows (see dates.holiday_days).
        days = holiday_days(country, subdivision, category, year)

        # Picking the chronologically earliest occurrence per key is right
        # for multi-day category runs (see docstring), but wrong for a
        # holiday whose "(observed)"/"(estimated)" shifted date happens to
        # fall *before* its own real date in this particular year (e.g. a
        # Saturday US federal holiday is observed the preceding Friday) -
        # that would otherwise import the suffixed name as the permanent,
        # never-updated CONF_EVENT_NAME. The plain (unsuffixed) occurrence
        # always wins when both exist, regardless of date order; "earliest"
        # only decides ties between two occurrences of the same suffix-ness.
        # key -> (occurrence, whether it is the plain one, its default name)
        earliest_by_key: dict[str, tuple[date, bool, str]] = {}
        for occurrence, default_name in days:
            # Without the note that the date is an estimate, in whatever
            # language the country writes it (see dates.holiday_base): the
            # same holiday must get the same key in a year its date is
            # announced and in one it is still calculated.
            key = holiday_base(country, default_name)
            is_plain = confirmed_name(country, default_name) == key
            current = earliest_by_key.get(key)
            if current is None:
                earliest_by_key[key] = (occurrence, is_plain, default_name)
                continue
            current_day, current_is_plain, _name = current
            if is_plain and not current_is_plain:
                earliest_by_key[key] = (occurrence, is_plain, default_name)
            elif is_plain == current_is_plain and occurrence < current_day:
                earliest_by_key[key] = (occurrence, is_plain, default_name)

        is_break_category = _category_has_breaks(country, category, subdivision)
        for key, (occurrence, _is_plain, default_name) in earliest_by_key.items():
            display_name = confirmed_name(
                country,
                (
                    holiday_name_on(country, subdivision, category, key, year, occurrence, language)
                    if language
                    else None
                )
                or default_name,
                language,
            )
            if is_break_category:
                breaks[(category, key)] = display_name
                continue
            standing = chosen.get(occurrence)
            if not standing or (category == "public" and standing[0][0] != "public"):
                chosen[occurrence] = [(category, key, display_name)]
            elif standing[0][0] == category:
                # A second holiday of this category on the same date.
                standing.append((category, key, display_name))

    # Which of these the whole country observes anyway, rather than this one
    # region. The country-level calendar (no subdiv) is exactly that list;
    # what a region's calendar has beyond it is what makes the region
    # different.
    #
    # Nationwide ones are stored with no subdivision at all, so importing
    # several regions of one country doesn't produce a "Christmas Day" per
    # region - they all resolve to the same identity and collapse into one
    # entry (see _import_unique_id), while the genuinely regional holidays
    # stay separate per region.
    # Case-folded, for the reason _import_unique_id gives: the library has
    # been known to change a name's capitalisation alone, and a region's
    # calendar and the country's need not have been built from the same
    # release of it.
    nationwide_keys: set[str] = set()
    if subdivision:
        for category in categories:
            nationwide_keys.update(
                holiday_base(country, name).casefold()
                for _day, name in holiday_days(country, None, category, year)
            )

    def _common(category: str, key: str) -> dict:
        return {
            CONF_EVENT_TYPE: TYPE_MARKET if is_market(country) else TYPE_HOLIDAY,
            CONF_COUNTRY: country,
            CONF_SUBDIVISION: None if key.casefold() in nationwide_keys else subdivision,
            CONF_CATEGORY: category,
            CONF_LANGUAGE: language,
            CONF_HOLIDAY_KEY: key,
            CONF_ICON: "",
            CONF_VIP: False,
        }

    rows: list[dict] = []

    for (category, key), display_name in breaks.items():
        common = _common(category, key)
        # Resolved against whichever calendar the rows are actually stored
        # under, for the same reason the observed check below is - and so
        # that what gets imported is exactly what the sensors will later
        # resolve, rather than something a region-only lookup implied.
        # Names for the blocks individually, where the library files two
        # different breaks under one composite name - "Osterferien" and
        # "Frühjahrsferien" instead of "Oster-/Frühjahrsferien" twice, the
        # second numbered (2). Empty when they can't be told apart, and then
        # the numbering is what distinguishes them.
        block_names = holiday_break_names(
            country, common[CONF_SUBDIVISION], category, key, year, language
        )
        for index, (first, last) in enumerate(
            holiday_break_blocks(country, common[CONF_SUBDIVISION], category, key, year)
        ):
            # A block with its own name needs no number after it.
            row_name = block_names[index] if index < len(block_names) else display_name
            row_block = 0 if block_names else index

            def _break_row(span: str, day: int = 0) -> dict:
                suffix = holiday_span_suffix(span_labels, span, row_block, day)
                return {
                    **common,
                    CONF_EVENT_NAME: holiday_label(row_name, suffix=suffix),
                    CONF_HOLIDAY_OBSERVED: False,
                    CONF_HOLIDAY_SPAN: span,
                    CONF_HOLIDAY_BLOCK: index,
                    CONF_HOLIDAY_SUFFIX: suffix,
                    **({CONF_HOLIDAY_DAY: day} if span == SPAN_DAY else {}),
                }

            if include_break_start:
                rows.append(_break_row(SPAN_START))
            # A one-day "break" (some countries file a single free day this
            # way) has the same first and last day - a separate end entry
            # would be a permanent duplicate of the start.
            if include_break_end and last != first:
                rows.append(_break_row(SPAN_END))
            if include_break_days:
                for offset in range((last - first).days + 1):
                    rows.append(_break_row(SPAN_DAY, offset))

    market_name = market_names().get(country) if is_market(country) else None
    for category, key, display_name in (
        row for standing in chosen.values() for row in standing
    ):
        common = _common(category, key)
        if market_name:
            # What the day is for the market, as the entry's own name (see
            # CONF_MARKET_STATUS); the holiday it is for stays the event name.
            common[CONF_MARKET_STATUS] = market_status_text(
                market_labels or {}, market_name, market_status(country, category, key, year)
            )
        if include_actual:
            rows.append({**common, CONF_EVENT_NAME: display_name, CONF_HOLIDAY_OBSERVED: False})
        # Skip a same-forever, pointless "(observed)" duplicate for a
        # holiday that never actually shifts (see _holiday_has_observed_variant) -
        # even a country that supports observed dates in general can still
        # have individual holidays fixed to a weekday that never needs one.
        # Checked against whichever calendar this row is actually stored
        # under - a nationwide row's shift is a property of the country, not
        # of the region it happened to be imported from.
        if include_observed and _holiday_has_observed_variant(
            country, common[CONF_SUBDIVISION], category, key, year
        ):
            rows.append(
                {**common, CONF_EVENT_NAME: f"{display_name} (observed)", CONF_HOLIDAY_OBSERVED: True}
            )
    return rows


def _holiday_preview_options(
    rows: list[dict], today: date, category_labels: dict[str, str] | None
) -> list[dict[str, str]]:
    """The holiday-import selection's checkboxes: one per queued row, in the
    order the holidays come up from today, each labelled with its name and
    next date - "Raksha Bandhan - 28.08.2026".

    The category follows in brackets when the import spans several, since
    the same list then mixes them. Values are the rows' indexes. Blocking -
    every date is worked out from the holiday data - so it runs in an
    executor.
    """
    options = []
    for index, row in enumerate(rows):
        try:
            occurrence = next_holiday_occurrence(
                row[CONF_COUNTRY],
                row.get(CONF_SUBDIVISION),
                row[CONF_CATEGORY],
                row[CONF_HOLIDAY_KEY],
                today,
                bool(row.get(CONF_HOLIDAY_OBSERVED)),
                **holiday_span_kwargs(row),
            )
        except (KeyError, NotImplementedError, ValueError):
            occurrence = None
        label = row[CONF_EVENT_NAME]
        # A market day's own note ("markets close at 1:00pm") is what its
        # category in brackets says already.
        if row[CONF_EVENT_TYPE] == TYPE_MARKET:
            label = market_reason(label)
        if occurrence is not None:
            label = f"{label} - {occurrence.strftime('%d.%m.%Y')}"
        if category_labels is not None:
            category = row[CONF_CATEGORY]
            label = f"{label} ({category_labels.get(category, category)})"
        options.append((occurrence or date.max, label.casefold(), {"value": str(index), "label": label}))
    options.sort(key=lambda option: option[:2])
    return [option for _occurrence, _name, option in options]


# Which step each shape's form lives on, in each of the two flows. Written
# out rather than built from the group name, so searching the file for a
# step id finds it.
_RECONFIGURE_STEPS = {
    GROUP_RECURRING: "async_step_reconfigure_recurring",
    GROUP_ONE_TIME: "async_step_reconfigure_one_time",
    GROUP_CUSTOM: "async_step_reconfigure_custom",
}
_EDIT_STEPS = {
    GROUP_RECURRING: "async_step_edit_recurring",
    GROUP_ONE_TIME: "async_step_edit_one_time",
    GROUP_CUSTOM: "async_step_edit_custom",
}


def _group_of(entry: ConfigEntry) -> str:
    """Which shape a stored event has (see EVENT_TYPE_GROUPS in const.py).

    Falls back to the yearly group, which is what an entry written by some
    future version with a type this one does not know should be shown as:
    a name, a type, a day and a month, which every event has.
    """
    return EVENT_TYPE_GROUP.get(entry.data.get(CONF_EVENT_TYPE), GROUP_RECURRING)


async def _entry_title(hass: HomeAssistant, data: dict) -> str:
    """Type-prefixed entry title, e.g. "Geburtstag: Anna Miller" (or just
    "Geburtstag: Anna" with no last name set) - the prefix makes the
    alphabetically-sorted entry list on the integration page group by type,
    and the search box match on any part of the name, first or last. See
    helpers.event_title for a stock exchange's day.
    """
    return event_title(await async_event_type_labels(hass), data)


class AnnualsConfigFlow(ConfigFlow, domain=DOMAIN):
    """Each event is its own config entry - lets Home Assistant's own
    Devices & Services search/list handle finding and managing events,
    instead of a custom picker menu.
    """

    VERSION = 1

    async def async_step_user(self, user_input=None):
        # First-ever "Add Integration" click: set up just the hub and its
        # calendars, with no event form - a fresh install shouldn't demand a
        # birthday before you've decided to add one. Every later click (once
        # the hub exists) adds a single event as before.
        hub_exists = any(
            entry.data.get(CONF_HUB) for entry in self.hass.config_entries.async_entries(DOMAIN)
        )
        if not hub_exists:
            return await self.async_step_hub()

        # Which shape the event has decides which fields its form can even
        # sensibly ask for (see EVENT_TYPE_GROUPS in const.py), and a
        # config-flow form cannot decide that from a field on itself - so it
        # is a menu, and each answer leads to a form carrying only its own
        # fields. Icons are supplied here rather than baked into each
        # translation string, so every language renders them identically
        # and changing one never means touching all 16 files.
        return self.async_show_menu(
            step_id="user",
            menu_options=[GROUP_RECURRING, GROUP_ONE_TIME, GROUP_CUSTOM],
            description_placeholders={
                "icon_recurring": "\U0001F382",
                "icon_one_time": "\u23F3",
                "icon_custom": "\U0001F5D3\uFE0F",
            },
        )

    async def async_step_recurring(self, user_input=None):
        return await self._async_add_event(GROUP_RECURRING, user_input)

    async def async_step_one_time(self, user_input=None):
        return await self._async_add_event(GROUP_ONE_TIME, user_input)

    async def async_step_custom(self, user_input=None):
        return await self._async_add_event(GROUP_CUSTOM, user_input)

    async def _async_add_event(self, group: str, user_input):
        """One of the three add forms - the step id is the group's name."""
        errors: dict[str, str] = {}
        if user_input is not None:
            data, errors = _validate_and_normalise(user_input)
            if data is not None:
                title = await _entry_title(self.hass, data)
                return self.async_create_entry(title=title, data=data)

        return self.async_show_form(
            step_id=group,
            data_schema=_event_schema(user_input, group=group),
            errors=errors,
        )

    async def async_step_import(self, import_data: dict):
        """Create one entry from a validated CSV row or holiday row (see
        AnnualsOptionsFlow.async_step_import_csv / async_step_import_holidays_options).

        Sets a unique_id so re-importing the same row - e.g. a centrally
        maintained CSV synced on a schedule, or re-running "Import public
        holidays" to pick up a newly-legislated one - updates the existing
        entry's data in place instead of creating a duplicate. Manually
        added events never get a unique_id, so this only affects entries
        that came from an import.
        """
        if import_data.get(CONF_EVENT_TYPE) in LIBRARY_TYPES:
            data, errors = _validate_and_normalise_holiday(import_data)
        else:
            data, errors = _validate_and_normalise(import_data)
        if data is None:
            _LOGGER.warning("Annuals import: skipped invalid row (%s)", errors)
            return self.async_abort(reason="invalid_import_row")

        # _validate_and_normalise(_holiday) rebuilds `data` from a fixed set
        # of keys, dropping anything else in import_data - re-attach the
        # import-source marker (see AnnualsOptionsFlow.async_step_import_review)
        # here rather than there, so it survives.
        if CONF_IMPORT_SOURCE in import_data:
            data[CONF_IMPORT_SOURCE] = import_data[CONF_IMPORT_SOURCE]

        await self.async_set_unique_id(self._import_identity(data))
        if data[CONF_EVENT_TYPE] in LIBRARY_TYPES:
            # A holiday row knows neither an icon nor a VIP flag - it always
            # arrives with none - so importing a country again, to pick up a
            # holiday that is new, must not take those off the entries that
            # are already there.
            for entry in self._async_current_entries(include_ignore=False):
                if entry.unique_id == self.unique_id:
                    data[CONF_ICON] = data[CONF_ICON] or entry.data.get(CONF_ICON, "")
                    data[CONF_VIP] = data[CONF_VIP] or bool(entry.data.get(CONF_VIP, False))
        title = await _entry_title(self.hass, data)
        # An update leaves an entry's title alone, which is right where the
        # title is the name and the name has not changed. A stock exchange
        # day's title also says what the day is for the market (see
        # helpers.event_title), and a re-import is how a day imported before
        # that wording existed gets it.
        if data[CONF_EVENT_TYPE] == TYPE_MARKET:
            for entry in self._async_current_entries(include_ignore=False):
                if entry.unique_id == self.unique_id and entry.title != title:
                    self.hass.config_entries.async_update_entry(entry, title=title)
        self._abort_if_unique_id_configured(updates=data, reload_on_update=True)

        return self.async_create_entry(title=title, data=data)

    def _import_identity(self, data: dict) -> str:
        """The unique id an imported row goes under.

        _import_unique_id leaves the last name out on purpose, so a row that
        gains one later still updates its entry. That also made one entry of
        two people who share a first name and a day - Anna Miller and Anna
        Smith, both born on the 3rd of May - the second overwriting the
        first. Where the entry already standing under the id carries a
        *different* last name, the row is someone else and gets an id with
        its own last name in it; an entry with no last name, or the same
        one, is still the same person.
        """
        unique_id = _import_unique_id(data)
        if data[CONF_EVENT_TYPE] in LIBRARY_TYPES:
            return unique_id
        last_name = (data.get(CONF_LAST_NAME) or "").strip().casefold()
        if not last_name:
            return unique_id
        for entry in self._async_current_entries(include_ignore=False):
            if entry.unique_id != unique_id:
                continue
            other = (entry.data.get(CONF_LAST_NAME) or "").strip().casefold()
            if other and other != last_name:
                return f"{unique_id}:{last_name}"
        return unique_id

    async def async_step_hub(self, user_input=None):
        """Create the shared hub entry - from the first "Add Integration"
        click (async_step_user) or programmatically as a safety net (see
        __init__.py's _async_ensure_hub). The unique_id makes it a singleton
        even if several callers race to create it.
        """
        await self.async_set_unique_id(HUB_UNIQUE_ID)
        self._abort_if_unique_id_configured()
        return self.async_create_entry(title=hub_title(self.hass), data={CONF_HUB: True})

    async def async_step_reconfigure(self, user_input=None):
        entry = self._get_reconfigure_entry()
        if entry.data.get(CONF_HUB):
            return self.async_abort(reason="hub_not_configurable")
        # A holiday or a market day has no day, month or year of its own (see
        # dates.py), and the yearly form would store some on it. What can be
        # changed on one is behind Configure - see async_step_holiday_menu.
        if entry.data.get(CONF_EVENT_TYPE) in LIBRARY_TYPES:
            return self.async_abort(reason="holiday_not_reconfigurable")

        # No menu when editing: this event has already chosen its shape, so
        # it goes straight to that shape's form. Which also means the type
        # dropdown there offers only that group's types - see
        # _event_type_selector.
        return await getattr(self, _RECONFIGURE_STEPS[_group_of(entry)])()

    async def async_step_reconfigure_recurring(self, user_input=None):
        return await self._async_reconfigure_event(GROUP_RECURRING, user_input)

    async def async_step_reconfigure_one_time(self, user_input=None):
        return await self._async_reconfigure_event(GROUP_ONE_TIME, user_input)

    async def async_step_reconfigure_custom(self, user_input=None):
        return await self._async_reconfigure_event(GROUP_CUSTOM, user_input)

    async def _async_reconfigure_event(self, group: str, user_input):
        """One of the three edit forms behind the overflow menu."""
        entry = self._get_reconfigure_entry()
        errors: dict[str, str] = {}
        if user_input is not None:
            data, errors = _validate_and_normalise(user_input)
            if data is not None:
                _keep_import_source(entry, data)
                title = await _entry_title(self.hass, data)
                return self.async_update_reload_and_abort(entry, title=title, data=data)

        return self.async_show_form(
            step_id=f"reconfigure_{group}",
            data_schema=_event_schema(
                user_input or dict(entry.data),
                group=group,
                known_type=entry.data.get(CONF_EVENT_TYPE),
            ),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return AnnualsOptionsFlow()


class AnnualsOptionsFlow(OptionsFlow):
    """For a single event entry: the same event form again, behind the
    prominent Configure button (reconfigure alone only shows up in the
    entry's overflow menu, which is easy to miss). For the "Annuals" hub
    entry: hub-level tools (CSV import, deleting everything) instead, since
    the hub has no event fields of its own to edit.
    """

    async def async_step_init(self, user_input=None):
        if self.config_entry.data.get(CONF_HUB):
            return await self.async_step_hub_menu()
        # A holiday has no day/month/year of its own to edit (its date is
        # resolved live per year - see dates.py) and no last name or VIP flag
        # either, so it gets its own reduced pair of screens rather than the
        # generic event form, which would offer six fields that either can't
        # apply or can't be changed.
        if self.config_entry.data.get(CONF_EVENT_TYPE) in LIBRARY_TYPES:
            return await self.async_step_holiday_menu()

        # Same as reconfigure above: the event's own shape decides which
        # form it gets, so there is no menu and no field it cannot use.
        return await getattr(self, _EDIT_STEPS[_group_of(self.config_entry)])()

    async def async_step_edit_recurring(self, user_input=None):
        return await self._async_edit_event(GROUP_RECURRING, user_input)

    async def async_step_edit_one_time(self, user_input=None):
        return await self._async_edit_event(GROUP_ONE_TIME, user_input)

    async def async_step_edit_custom(self, user_input=None):
        return await self._async_edit_event(GROUP_CUSTOM, user_input)

    async def _async_edit_event(self, group: str, user_input):
        """One of the three edit forms behind the Configure button."""
        entry = self.config_entry
        errors: dict[str, str] = {}
        if user_input is not None:
            data, errors = _validate_and_normalise(user_input)
            if data is not None:
                _keep_import_source(entry, data)
                title = await _entry_title(self.hass, data)
                self.hass.config_entries.async_update_entry(entry, title=title, data=data)
                self.hass.config_entries.async_schedule_reload(entry.entry_id)
                return self.async_create_entry(title="", data={})

        return self.async_show_form(
            step_id=f"edit_{group}",
            data_schema=_event_schema(
                user_input or dict(entry.data),
                group=group,
                known_type=entry.data.get(CONF_EVENT_TYPE),
            ),
            errors=errors,
        )

    async def async_step_import_csv(self, user_input=None):
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                rows, row_errors = await self.hass.async_add_executor_job(
                    _parse_uploaded_csv, self.hass, user_input["csv_file"]
                )
            # ValueError covers a stale upload id: process_uploaded_file
            # deletes the file once it has been read, so re-submitting the same
            # form - after a "no valid rows" error, or after a restart - hands
            # it an id that no longer exists. Without this the flow died with
            # "Unknown error occurred" instead of its own message. The ICS and
            # vCard steps have always caught it; these two had not.
            # UnicodeDecodeError is a ValueError, so it is covered too.
            except (OSError, ValueError, csv.Error):
                errors["base"] = "invalid_csv"
            else:
                for message in row_errors:
                    _LOGGER.warning("Annuals CSV import: %s", message)

                if not rows:
                    errors["base"] = "no_valid_rows"
                else:
                    # Awaited sequentially, not fired off via async_create_task -
                    # each row's unique_id dedup check (see _import_unique_id)
                    # must see every earlier row already committed, or two rows
                    # (or two overlapping import runs) that should collapse into
                    # one entry could each independently conclude "no existing
                    # entry yet" and both create one, i.e. a real duplicate.
                    for row in rows:
                        await self.hass.config_entries.flow.async_init(
                            DOMAIN, context={"source": SOURCE_IMPORT}, data=row
                        )
                    return self.async_abort(
                        reason="import_started",
                        description_placeholders={
                            "created": str(len(rows)),
                            "skipped": str(len(row_errors)),
                        },
                    )

        return self.async_show_form(
            step_id="import_csv",
            data_schema=_csv_schema(),
            errors=errors,
        )

    async def async_step_import_ics(self, user_input=None):
        """Step 1 of 3: upload an ICS calendar (e.g. a phone's exported
        Birthdays calendar) and parse it into candidate rows.

        No entries are created here - parsed rows are stashed on the flow
        instance and handed to the shared async_step_import_options next
        (also used by vCard import), so the user can review/correct the
        proposed name split before anything is actually imported (unlike CSV
        import, which imports directly).
        """
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                rows, row_errors = await self.hass.async_add_executor_job(
                    _parse_uploaded_ics, self.hass, user_input["ics_file"]
                )
            except (OSError, ValueError):
                errors["base"] = "invalid_ics"
            else:
                for message in row_errors:
                    _LOGGER.warning("Annuals ICS import: %s", message)

                if not rows:
                    errors["base"] = "no_valid_entries"
                else:
                    for row in rows:
                        row["include"] = True
                    self._import_rows = rows
                    self._import_skipped = len(row_errors)
                    self._import_review_page = 0
                    self._import_swap_applied = False
                    self._import_use_description_year = False
                    self._import_row_type_mode = False
                    self._import_fixed_event_type = None
                    self._import_source = "ics"
                    self._import_source_label = "ICS"
                    return await self.async_step_import_options()

        return self.async_show_form(
            step_id="import_ics",
            data_schema=_ics_schema(),
            errors=errors,
            last_step=False,
        )

    async def async_step_import_vcard_menu(self, user_input=None):
        """Entry point for vCard import - a contact's birthday and its other
        dates (anniversaries, custom dates) go through different branches of
        the wizard, since only birthdays share a single batch-wide event
        type (see async_step_import_vcard_other_dates).
        """
        return self.async_show_menu(
            step_id="import_vcard_menu",
            menu_options=["import_vcard", "import_vcard_other_dates"],
        )

    async def async_step_import_vcard(self, user_input=None):
        """Step 1 of 3: upload a vCard (.vcf) export (e.g. from a phone's
        Contacts app) and parse it into candidate rows.

        Unlike ICS, vCard has a structured N (name) property and a BDAY
        property with its own defined "year unknown" form - see
        _vcard_name_parts/_parse_vcard_bday - so no guessing is needed there.
        From here on it's the exact same shared wizard as ICS import.
        """
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                rows, row_errors = await self.hass.async_add_executor_job(
                    _parse_uploaded_vcard, self.hass, user_input["vcard_file"]
                )
            except (OSError, ValueError):
                errors["base"] = "invalid_vcard"
            else:
                for message in row_errors:
                    _LOGGER.warning("Annuals vCard import: %s", message)

                if not rows:
                    errors["base"] = "no_valid_vcard_entries"
                else:
                    for row in rows:
                        row["include"] = True
                    self._import_rows = rows
                    self._import_skipped = len(row_errors)
                    self._import_review_page = 0
                    self._import_swap_applied = False
                    self._import_use_description_year = False
                    self._import_row_type_mode = False
                    # Always birthdays here (that's the whole point of this
                    # branch vs. "other dates") - no batch-wide type choice
                    # needed, unlike ICS where the source calendar isn't
                    # necessarily birthdays specifically.
                    self._import_fixed_event_type = TYPE_BIRTHDAY
                    self._import_source = "vcard"
                    self._import_source_label = "vCard"
                    return await self.async_step_import_options()

        return self.async_show_form(
            step_id="import_vcard",
            data_schema=_vcard_schema(),
            errors=errors,
            last_step=False,
        )

    async def async_step_import_vcard_other_dates(self, user_input=None):
        """Step 1 of 3 (other-dates branch): upload a vCard (.vcf) export and
        parse it into candidate rows for every date *except* birthdays - the
        standard ANNIVERSARY property, plus Apple/Google's "custom date"
        item<N>.X-ABDATE/X-ABLABEL pairs (see _extract_vcard_other_dates).

        Unlike every other import branch, each row here can end up a
        different event type (an anniversary and an arbitrary custom date
        aren't the same thing) - self._import_row_type_mode gates the
        shared options/review steps into showing a per-row type selector
        instead of one type for the whole batch.
        """
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                rows, row_errors = await self.hass.async_add_executor_job(
                    _parse_uploaded_vcard_other_dates, self.hass, user_input["vcard_file"]
                )
            except (OSError, ValueError):
                errors["base"] = "invalid_vcard"
            else:
                for message in row_errors:
                    _LOGGER.warning("Annuals vCard import: %s", message)

                if not rows:
                    errors["base"] = "no_valid_vcard_dates"
                else:
                    for row in rows:
                        row["include"] = True
                    self._import_rows = rows
                    self._import_skipped = len(row_errors)
                    self._import_review_page = 0
                    self._import_swap_applied = False
                    self._import_use_description_year = False
                    self._import_row_type_mode = True
                    self._import_fixed_event_type = None
                    self._import_source = "vcard"
                    self._import_source_label = "vCard"
                    return await self.async_step_import_options()

        return self.async_show_form(
            step_id="import_vcard_other_dates",
            data_schema=_vcard_schema(),
            errors=errors,
            last_step=False,
        )

    async def async_step_import_options(self, user_input=None):
        """Step 2 of 3 (shared by ICS and vCard import): global settings
        applied to every parsed entry before the per-entry review step first
        renders - a swap here must be decided before those fields are first
        prefilled, since a flow step can't reactively re-render itself when a
        checkbox changes.

        Also the review step's back-button target from its first page, in
        which case the current choices are prefilled rather than reset.
        """
        if user_input is not None:
            swap_requested = bool(user_input.get("swap_names"))
            # Toggled *relative to* the currently-applied state, not a reset
            # to the original parse - correct whether this is the first time
            # through or a return visit via the back button, and never
            # double-swaps (or undoes a manual edit made in between) if the
            # user just confirms the same choice again.
            if swap_requested != self._import_swap_applied:
                for row in self._import_rows:
                    row["first_name"], row["last_name"] = row["last_name"], row["first_name"]
                self._import_swap_applied = swap_requested

            # Same toggle-relative-to-applied-state approach as swap above -
            # only touches "year" when the choice actually changes, so a
            # manual year edit made in a previous visit to review survives
            # re-confirming the same choice on a later back-navigation.
            use_description_year_requested = bool(user_input.get("use_description_year"))
            if use_description_year_requested != getattr(
                self, "_import_use_description_year", False
            ):
                for row in self._import_rows:
                    if use_description_year_requested:
                        if row.get("description_year") is not None:
                            row["year"] = row["description_year"]
                    elif "dtstart_year" in row:
                        row["year"] = row["dtstart_year"]
                self._import_use_description_year = use_description_year_requested

            if self._import_fixed_event_type:
                self._import_event_type = self._import_fixed_event_type
            elif not self._import_row_type_mode:
                self._import_event_type = user_input[CONF_EVENT_TYPE]
            return await self.async_step_import_review()

        return self.async_show_form(
            step_id="import_options",
            data_schema=_import_options_schema(
                {
                    "swap_names": self._import_swap_applied,
                    "use_description_year": getattr(
                        self, "_import_use_description_year", False
                    ),
                    CONF_EVENT_TYPE: getattr(self, "_import_event_type", TYPE_BIRTHDAY),
                },
                include_description_year=(self._import_source == "ics"),
                include_event_type=not (self._import_row_type_mode or self._import_fixed_event_type),
            ),
            description_placeholders={"source_label": self._import_source_label},
            last_step=False,
        )

    def _import_review_field_keys(self, index: int, row: dict) -> dict[str, str]:
        # Built as the literal, readable label text itself rather than a
        # translation-lookup key - strings.json has no way to express N
        # per-index labels for an arbitrarily long, dynamically parsed list,
        # and HA's flow forms show a field's raw schema key verbatim when no
        # translation string matches it (same trick as _HUB_TITLE in
        # helpers.py, used there for the same "can't route through
        # strings.json" reason). English-only by construction - see README.
        return {
            "include": f"{index + 1}. Import this entry",
            "first": f'{index + 1}. First name (was: "{row["summary"]}")',
            "last": f"{index + 1}. Last name",
            "day": f"{index + 1}. Day",
            "month": f"{index + 1}. Month",
            "year": f"{index + 1}. Year (leave empty if unknown)",
            "type": f'{index + 1}. Event type (detected label: "{row.get("detected_label")}")',
        }

    async def async_step_import_review(self, user_input=None):
        """Step 3 of 3 (shared by ICS and vCard import, repeated per page):
        review/edit a page of entries, or finish and import on the last page.

        Reuses this same step_id across pages instead of rendering every
        parsed entry in one unbounded form - large contact lists stay
        reviewable a page at a time. A "go back" field (top of the form)
        returns to the previous page, or to the options step from page one.
        """
        start = self._import_review_page * _IMPORT_REVIEW_PAGE_SIZE
        page = list(enumerate(self._import_rows))[start : start + _IMPORT_REVIEW_PAGE_SIZE]
        is_last_page = start + _IMPORT_REVIEW_PAGE_SIZE >= len(self._import_rows)

        if user_input is not None:
            for index, row in page:
                keys = self._import_review_field_keys(index, row)
                row["first_name"] = (user_input.get(keys["first"]) or "").strip()
                row["last_name"] = (user_input.get(keys["last"]) or "").strip()
                day_raw = user_input.get(keys["day"])
                row["day"] = int(day_raw) if day_raw is not None else row["day"]
                month_raw = user_input.get(keys["month"])
                row["month"] = int(month_raw) if month_raw is not None else row["month"]
                year_raw = user_input.get(keys["year"])
                row["year"] = int(year_raw) if year_raw not in (None, "") else None
                # Under the label the box was shown with: on a possible
                # duplicate that is the plain one with the warning appended
                # (see below), and read under the plain one alone an unticked
                # box was never found - the row was imported regardless.
                row["include"] = bool(
                    user_input.get(row.get("include_key") or keys["include"], True)
                )
                if self._import_row_type_mode:
                    row["event_type"] = user_input.get(keys["type"], row["event_type"])
                if row.get("duplicate_of"):
                    force_new_key = _ics_force_new_key(index, row["duplicate_of_label"])
                    row["force_new"] = bool(user_input.get(force_new_key, False))

            if user_input.get("go_back"):
                if self._import_review_page > 0:
                    self._import_review_page -= 1
                    return await self.async_step_import_review()
                return await self.async_step_import_options()

            if not is_last_page:
                self._import_review_page += 1
                return await self.async_step_import_review()

            created = 0
            updated = 0
            for row in self._import_rows:
                if not row.get("include"):
                    continue
                candidate = {
                    CONF_EVENT_NAME: row["first_name"],
                    CONF_LAST_NAME: row["last_name"],
                    CONF_EVENT_TYPE: row.get("event_type") or self._import_event_type,
                    CONF_DAY: row["day"],
                    CONF_MONTH: row["month"],
                    CONF_YEAR: row["year"],
                    CONF_ICON: "",
                    CONF_VIP: False,
                }
                data, errors = _validate_and_normalise(candidate)
                if data is None:
                    _LOGGER.warning(
                        "Annuals %s import: skipped invalid row (%s)", self._import_source, errors
                    )
                    continue

                duplicate_entry_id = row.get("duplicate_of")
                if duplicate_entry_id and not row.get("force_new"):
                    entry = self.hass.config_entries.async_get_entry(duplicate_entry_id)
                    if entry is not None:
                        # Only what the file knows about: its name, type and
                        # date. The icon, the VIP flag, the linked person and
                        # where the entry came from are not in a calendar or
                        # a contact, and writing the row over the whole entry
                        # reset every one of them.
                        merged = {**entry.data, **{key: data[key] for key in _IMPORT_REVIEW_KEYS}}
                        # A file that does not know the year is no reason to
                        # forget one that was known.
                        if data.get(CONF_YEAR) is None and entry.data.get(CONF_YEAR):
                            merged[CONF_YEAR] = entry.data[CONF_YEAR]
                        title = await _entry_title(self.hass, merged)
                        self.hass.config_entries.async_update_entry(entry, title=title, data=merged)
                        self.hass.config_entries.async_schedule_reload(entry.entry_id)
                        updated += 1
                        continue

                # Marks this as created by this import specifically (unlike
                # an update above, which leaves whatever the matched entry
                # already was untouched) - see "Remove ICS/vCard-imported
                # events".
                data[CONF_IMPORT_SOURCE] = self._import_source
                # Awaited sequentially, not fired off via async_create_task -
                # see the matching comment in async_step_import_csv on why:
                # each row's unique_id dedup check must see every earlier row
                # already committed, or two rows that should collapse into
                # one entry could each independently create a duplicate.
                await self.hass.config_entries.flow.async_init(
                    DOMAIN, context={"source": SOURCE_IMPORT}, data=data
                )
                created += 1

            skipped = len(self._import_rows) - created - updated + self._import_skipped
            return self.async_abort(
                reason="ics_import_started",
                description_placeholders={
                    "created": str(created),
                    "updated": str(updated),
                    "skipped": str(skipped),
                },
            )

        legend_lines = []
        schema_dict: dict = {vol.Optional("go_back", default=False): selector({"boolean": {}})}
        for index, row in page:
            keys = self._import_review_field_keys(index, row)
            year_str = str(row["year"]) if row["year"] else "?"
            # "•" prefix is deliberate - the description is rendered as
            # Markdown, and a line starting with "<number>. " is parsed as an
            # ordered-list item and renumbered from 1 regardless of the
            # literal digit typed here, which would show 1, 2, 3... instead
            # of the correct 21, 22, 23... on page 2+. Prefixing with a
            # non-list-marker character keeps the real index visible as-is.
            label_suffix = f' ({row["detected_label"]})' if self._import_row_type_mode else ""
            line = (
                f'• {index + 1}. "{row["summary"]}" → '
                f'{row["day"]:02d}.{row["month"]:02d}.{year_str}{label_suffix}'
            )

            duplicate = _find_import_duplicate(
                self.hass,
                row.get("event_type") or self._import_event_type,
                row["day"],
                row["month"],
                row["first_name"],
                row["last_name"],
            )
            include_label = keys["include"]
            if duplicate is not None:
                existing_full = full_name(duplicate.data)
                row["duplicate_of"] = duplicate.entry_id
                row["duplicate_of_label"] = existing_full
                warning = f' — ⚠ possible duplicate of existing "{existing_full}"'
                existing_day = duplicate.data.get(CONF_DAY)
                existing_month = duplicate.data.get(CONF_MONTH)
                if (existing_day, existing_month) != (row["day"], row["month"]):
                    # Same name, different date - matched via the exact
                    # name-only fallback in _find_import_duplicate, not the
                    # day/month-based match, so the date mismatch itself
                    # needs calling out or this warning looks like a bug.
                    warning += f" (existing entry is on {existing_day:02d}.{existing_month:02d})"
                line += warning
                include_label += warning
            else:
                row.pop("duplicate_of", None)
                row.pop("duplicate_of_label", None)
            legend_lines.append(line)

            row["include_key"] = include_label
            schema_dict[
                vol.Optional(include_label, default=row.get("include", True))
            ] = selector({"boolean": {}})
            if duplicate is not None:
                force_new_key = _ics_force_new_key(index, existing_full)
                schema_dict[
                    vol.Optional(force_new_key, default=row.get("force_new", False))
                ] = selector({"boolean": {}})
            schema_dict[vol.Optional(keys["first"], default=row["first_name"])] = str
            # No default= here - same reason as the year field just below
            # (and the standalone event form's own last_name field): an
            # emptied optional field is omitted from the submitted payload,
            # so a schema default= would make voluptuous silently refill it
            # with the old last name, making it impossible to actually clear
            # one during review.
            schema_dict[
                vol.Optional(keys["last"], description={"suggested_value": row["last_name"]})
            ] = str
            schema_dict[vol.Optional(keys["day"], default=row["day"])] = selector(
                {"number": {"min": 1, "max": 31, "mode": "box"}}
            )
            schema_dict[vol.Optional(keys["month"], default=str(row["month"]))] = _month_selector()
            schema_dict[
                vol.Optional(keys["year"], description={"suggested_value": row["year"]})
            ] = selector({"number": {"min": 1, "max": 9999, "mode": "box"}})
            if self._import_row_type_mode:
                schema_dict[
                    vol.Optional(keys["type"], default=row["event_type"])
                ] = _event_type_selector(_IMPORT_EVENT_TYPES)

        total_pages = (len(self._import_rows) + _IMPORT_REVIEW_PAGE_SIZE - 1) // _IMPORT_REVIEW_PAGE_SIZE
        return self.async_show_form(
            step_id="import_review",
            data_schema=vol.Schema(schema_dict),
            description_placeholders={
                "source_label": self._import_source_label,
                "page": str(self._import_review_page + 1),
                "total_pages": str(total_pages),
                "legend": "\n".join(legend_lines),
            },
            last_step=is_last_page,
        )

    async def async_step_remove_ics_imports(self, user_input=None):
        """Bulk-remove only the entries created by "Import events from ICS
        calendar" (CONF_IMPORT_SOURCE == "ics") - never entries an ICS import
        merely updated (see async_step_import_review's duplicate handling),
        manually added events, or CSV/vCard imports.
        """
        entries = [
            entry
            for entry in self.hass.config_entries.async_entries(DOMAIN)
            if entry.data.get(CONF_IMPORT_SOURCE) == "ics"
        ]
        if not entries:
            return self.async_abort(reason="no_ics_imports")

        if user_input is not None:
            for entry in entries:
                await self.hass.config_entries.async_remove(entry.entry_id)
            return self.async_abort(
                reason="ics_imports_removed",
                description_placeholders={"count": str(len(entries))},
            )

        return self.async_show_form(
            step_id="remove_ics_imports",
            data_schema=vol.Schema({}),
            description_placeholders={"count": str(len(entries))},
        )

    async def async_step_remove_vcard_imports(self, user_input=None):
        """Bulk-remove only the entries created by "Import events from vCard"
        (CONF_IMPORT_SOURCE == "vcard") - mirrors async_step_remove_ics_imports.
        """
        entries = [
            entry
            for entry in self.hass.config_entries.async_entries(DOMAIN)
            if entry.data.get(CONF_IMPORT_SOURCE) == "vcard"
        ]
        if not entries:
            return self.async_abort(reason="no_vcard_imports")

        if user_input is not None:
            for entry in entries:
                await self.hass.config_entries.async_remove(entry.entry_id)
            return self.async_abort(
                reason="vcard_imports_removed",
                description_placeholders={"count": str(len(entries))},
            )

        return self.async_show_form(
            step_id="remove_vcard_imports",
            data_schema=vol.Schema({}),
            description_placeholders={"count": str(len(entries))},
        )

    async def async_step_export_csv(self, user_input=None):
        """One-click export: no form, just a link to download the CSV as a
        real file. The link is a short-lived signed URL (AnnualsExportCsvView
        requires a session, which a flow's description text has no way to
        carry) pointing at the same export the file also gets embedded below
        as a copyable fallback, in case the link can't be opened for some
        reason. See services.py's export_csv action for the
        scriptable/host-file-writing equivalent.
        """
        csv_text, count = export_csv_text(self.hass)
        if count == 0:
            return self.async_abort(reason="no_events_to_export")
        download_url = async_sign_path(self.hass, EXPORT_CSV_URL, timedelta(minutes=5))
        return self.async_abort(
            reason="csv_exported",
            description_placeholders={"count": str(count), "csv": csv_text, "url": download_url},
        )

    async def async_step_import_holidays(self, user_input=None):
        """Step 1 of importing public holidays: pick a country.

        Always continues to async_step_import_holidays_options - even a
        country with no subdivisions and only one category/language still
        has the actual/observed-date toggles to decide on there.
        """
        if user_input is not None:
            self._holiday_country = user_input[CONF_COUNTRY]
            return await self.async_step_import_holidays_options()

        return self.async_show_form(
            step_id="import_holidays",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_COUNTRY): selector(
                        {"country": {"countries": _SUPPORTED_HOLIDAY_COUNTRIES}}
                    )
                }
            ),
            last_step=False,
        )

    async def async_step_import_markets(self, user_input=None):
        """Step 1 of importing a stock exchange's days: pick the market.

        A wizard of its own rather than the holiday import's. A market has no
        regions, no observed dates and no school breaks - its calendar lists
        the days it is actually closed - and what it creates are not holidays
        but TYPE_MARKET entries, under their own wording. Underneath, the rows
        are built, picked and stored by the same code as a country's (see
        _async_finish_holiday_import), with the market's code where a
        country's would be (see dates.market_names).

        Listed by name with the code after it, since a market is known by
        its name. The names are the library's own and proper names, so they
        are the same in every language, like the countries' codes.
        """
        if user_input is not None:
            self._holiday_country = user_input[CONF_MARKET]
            # Unlike the countries, which the library imports with itself, a
            # market's module is only imported on first use - done here, in
            # an executor, rather than by the next form in the event loop.
            await self.hass.async_add_executor_job(library_calendar, self._holiday_country)
            cls = _country_class(self._holiday_country)
            # Only the kinds of day the market actually has this year - the
            # year the import reads (see _build_holiday_rows). Sydney still
            # lists no-settlement days as a kind, but has had none since 2017.
            self._market_categories = await self.hass.async_add_executor_job(
                _market_categories, self._holiday_country, date.today().year
            )
            # Nothing to choose, nothing to ask: the European Central Bank has
            # one kind of day and names them in one language.
            if len(self._market_categories) < 2 and len(cls.supported_languages) < 2:
                return await self._async_finish_market_import(
                    self._market_categories, _default_language(cls)
                )
            return await self.async_step_import_markets_options()

        names = await self.hass.async_add_executor_job(market_names)
        options = sorted(
            ({"value": code, "label": f"{name} ({code})"} for code, name in names.items()),
            key=lambda option: option["label"].casefold(),
        )
        return self.async_show_form(
            step_id="import_markets",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_MARKET): selector(
                        {"select": {"options": options, "mode": "dropdown"}}
                    )
                }
            ),
            last_step=False,
        )

    async def async_step_import_markets_options(self, user_input=None):
        """Step 2, where a market has a choice: which kinds of its days - the
        days it is closed, the days it closes early, the days it does not
        settle - and the language of their names."""
        market = self._holiday_country
        cls = _country_class(market)
        offered = getattr(self, "_market_categories", None) or list(cls.supported_categories)
        default_category = "public" if "public" in offered else offered[0]
        errors: dict[str, str] = {}
        placeholders: dict[str, str] = {}
        if user_input is not None:
            categories = user_input.get(FORM_CATEGORIES) or [default_category]
            language = user_input.get(CONF_LANGUAGE) or _default_language(cls)
            empty = await self.hass.async_add_executor_job(
                _empty_category, market, [], categories, date.today().year
            )
            if empty is None:
                return await self._async_finish_market_import(categories, language)
            # Sydney's no-settlement days ended in 2017 - the kind is still
            # in the data, the days are not.
            labels = await async_category_labels(self.hass, "market_category")
            errors["base"] = "market_category_empty"
            placeholders = {
                "category": labels.get(empty[0], empty[0]),
                "where": holiday_source_label(market),
                "year": str(date.today().year),
            }

        fields: dict = {}
        if len(offered) > 1:
            fields[vol.Required(FORM_CATEGORIES, default=[default_category])] = selector(
                {
                    "select": {
                        "options": offered,
                        "multiple": True,
                        "translation_key": "market_category",
                    }
                }
            )
        if len(cls.supported_languages) > 1:
            fields[vol.Optional(CONF_LANGUAGE, default=_default_language(cls))] = selector(
                {"select": {"options": list(cls.supported_languages), "mode": "dropdown"}}
            )
        schema = vol.Schema(fields)
        if user_input is not None:
            schema = self.add_suggested_values_to_schema(schema, user_input)
        return self.async_show_form(
            step_id="import_markets_options",
            data_schema=schema,
            errors=errors,
            description_placeholders={"country": holiday_source_label(market), **placeholders},
            last_step=False,
        )

    async def _async_finish_market_import(self, categories: list[str], language: str | None):
        """A market's days, built like a country's: no region, the date the
        market is actually closed (its calendar has no other), no breaks."""
        return await self._async_finish_holiday_import(
            self._holiday_country, [], categories, language, True, False, True, False, False
        )

    async def async_step_import_holidays_options(self, user_input=None):
        """Step 2: actual/observed-date toggles, plus subdivision/categories/
        language when the country has more than one meaningful choice there.
        """
        country = self._holiday_country
        if user_input is not None:
            cls = _country_class(country)
            # A list since regions became multi-select; an older single-value
            # payload (or none at all) still normalises to the same shape.
            picked = user_input.get(CONF_SUBDIVISION) or []
            subdivisions = list(picked) if isinstance(picked, list) else [picked]
            categories = user_input.get(FORM_CATEGORIES) or [_default_category(cls)]
            language = user_input.get(CONF_LANGUAGE) or _default_language(cls)
            include_actual = user_input.get(FORM_INCLUDE_ACTUAL, True)
            include_observed = user_input.get(FORM_INCLUDE_OBSERVED, False)
            empty = await self.hass.async_add_executor_job(
                _empty_category, country, subdivisions, categories, date.today().year
            )
            if empty is not None:
                category, regions = empty
                labels = await async_category_labels(self.hass)
                where = holiday_source_label(country)
                if subdivisions:
                    where = f"{where} ({', '.join(subdivisions)})"
                return await self._async_show_holiday_options(
                    user_input,
                    {"base": "category_needs_region" if regions else "category_empty"},
                    {
                        "category": labels.get(category, category),
                        "where": where,
                        "regions": ", ".join(regions),
                        "year": str(date.today().year),
                    },
                )
            return await self._async_finish_holiday_import(
                country,
                subdivisions,
                categories,
                language,
                include_actual,
                include_observed,
                user_input.get(FORM_BREAK_START, True),
                user_input.get(FORM_BREAK_END, False),
                user_input.get(FORM_BREAK_DAYS, False),
            )

        return await self._async_show_holiday_options()

    async def _async_show_holiday_options(
        self,
        user_input: dict | None = None,
        errors: dict[str, str] | None = None,
        placeholders: dict[str, str] | None = None,
    ):
        """The options form, empty or - after an error - with what was picked."""
        country = self._holiday_country
        # The sentence about multi-day breaks is a placeholder rather than
        # part of the description, because it only applies to the handful of
        # countries whose data actually has breaks - for everyone else the
        # three checkboxes it points at aren't on the form at all, and the
        # sentence would describe something that isn't there.
        breaks_note = ""
        if _country_has_breaks(country):
            breaks_note = f"\n\n{await async_break_note(self.hass)}"
        schema = _holiday_options_schema(country)
        if user_input is not None:
            schema = self.add_suggested_values_to_schema(schema, user_input)
        return self.async_show_form(
            step_id="import_holidays_options",
            data_schema=schema,
            errors=errors or {},
            description_placeholders={
                "country": holiday_source_label(country),
                "breaks": breaks_note,
                **(placeholders or {}),
            },
            last_step=False,
        )

    async def _async_finish_holiday_import(
        self,
        country: str,
        subdivisions: list[str] | str | None,
        categories: list[str],
        language: str | None,
        include_actual: bool = True,
        include_observed: bool = False,
        include_break_start: bool = True,
        include_break_end: bool = False,
        include_break_days: bool = False,
    ):
        if not isinstance(subdivisions, list):
            subdivisions = [subdivisions] if subdivisions else []
        # [None] rather than [] so a country-wide import still runs one pass.
        rows: list[dict] = []
        seen: set[str] = set()
        # Fetched here, in the event loop, and passed down: the row building
        # itself runs in an executor, where translations aren't reachable.
        span_labels = await async_span_labels(self.hass)
        market_labels = await async_market_status_labels(self.hass) if is_market(country) else None
        for subdivision in subdivisions or [None]:
            built = await self.hass.async_add_executor_job(
                _build_holiday_rows,
                country,
                subdivision,
                categories,
                language,
                include_actual,
                include_observed,
                include_break_start,
                include_break_end,
                include_break_days,
                span_labels,
                market_labels,
            )
            # Several regions of one country produce the same nationwide rows
            # (see _build_holiday_rows) - queueing each of them once keeps the
            # reported count honest, rather than counting a holiday once per
            # region and letting the unique_id dedup quietly collapse them.
            for row in built:
                identity = _import_unique_id(row)
                if identity in seen:
                    continue
                seen.add(identity)
                rows.append(row)
        # Rows another category already covers on disk are dropped here, so
        # the selection lists only what an import would really add or update.
        # What a row would supersede is worked out again for the rows
        # actually picked (see _async_apply_holiday_import) - an entry is only
        # replaced on account of a holiday that is really being imported.
        rows, _superseded = await self.hass.async_add_executor_job(
            _resolve_category_clashes,
            list(self.hass.config_entries.async_entries(DOMAIN)),
            rows,
        )
        self._holiday_rows = rows
        self._holiday_multi_category = len(categories) > 1
        if not rows:
            return await self._async_apply_holiday_import([])
        if is_market(country):
            return await self.async_step_import_markets_select()
        return await self.async_step_import_holidays_select()

    async def async_step_import_holidays_select(self, user_input=None):
        """Step 3: the holidays this import would add, each with its next
        date, and a checkbox for each - only the ticked ones are imported.

        Ticked from the start: everything, when none of these holidays is in
        Annuals yet; otherwise only the ones that already are. A re-import
        then updates what is there and leaves out what was deleted since,
        instead of quietly bringing it back. Unticking a holiday that is
        already in Annuals leaves that entry as it is - removing is what
        "Remove imported holidays" is for.
        """
        return await self._async_show_selection("import_holidays_select", user_input)

    async def async_step_import_markets_select(self, user_input=None):
        """The same last step for a stock exchange's days, in its own words."""
        return await self._async_show_selection("import_markets_select", user_input)

    async def _async_show_selection(self, step_id: str, user_input: dict | None):
        market = is_market(self._holiday_country)
        rows = self._holiday_rows
        known = {entry.unique_id for entry in self.hass.config_entries.async_entries(DOMAIN)}
        existing = [str(index) for index, row in enumerate(rows) if _import_unique_id(row) in known]

        errors: dict[str, str] = {}
        if user_input is not None:
            picked = {int(value) for value in user_input.get(FORM_HOLIDAYS) or []}
            if picked:
                return await self._async_apply_holiday_import(
                    [row for index, row in enumerate(rows) if index in picked]
                )
            errors["base"] = "no_market_day_selected" if market else "no_holiday_selected"

        category_labels = (
            await async_category_labels(
                self.hass, "market_category" if market else "holiday_category"
            )
            if self._holiday_multi_category
            else None
        )
        options = await self.hass.async_add_executor_job(
            _holiday_preview_options, rows, date.today(), category_labels
        )
        default = (
            list(user_input.get(FORM_HOLIDAYS) or [])
            if user_input is not None
            else existing or [option["value"] for option in options]
        )
        return self.async_show_form(
            step_id=step_id,
            data_schema=vol.Schema(
                {
                    # "list" spelled out: a select with more than a handful
                    # of options otherwise turns into a dropdown, and the
                    # point of this step is to see every holiday at once.
                    vol.Optional(FORM_HOLIDAYS, default=default): selector(
                        {"select": {"options": options, "multiple": True, "mode": "list"}}
                    )
                }
            ),
            errors=errors,
            description_placeholders={
                "country": holiday_source_label(self._holiday_country),
                "count": str(len(rows)),
            },
            last_step=True,
        )

    async def _async_apply_holiday_import(self, rows: list[dict]):
        """Import the picked holiday rows and report how it went."""
        country = holiday_source_label(self._holiday_country)
        # How many of these will land on an entry that already exists, so the
        # result can say so. Counted before anything is queued - afterwards
        # every row matches something and the distinction is gone. It matters
        # now that nationwide holidays are shared across a country's regions
        # (see _build_holiday_rows): importing a second region legitimately
        # re-queues them, and a bare total would look like nothing happened.
        # One entry per holiday, whatever categories it has been imported
        # under. _build_holiday_rows already merges the categories of *this*
        # import by date; this does the same against the entries already on
        # disk, which it cannot see. See _resolve_category_clashes.
        rows, superseded = await self.hass.async_add_executor_job(
            _resolve_category_clashes,
            list(self.hass.config_entries.async_entries(DOMAIN)),
            rows,
        )
        for entry in superseded:
            _LOGGER.warning(
                "Annuals: removing %s (%s) - the same date is being imported as public",
                entry.title,
                entry.data.get(CONF_CATEGORY),
            )
            await self.hass.config_entries.async_remove(entry.entry_id)

        known = {entry.unique_id for entry in self.hass.config_entries.async_entries(DOMAIN)}
        updated = sum(1 for row in rows if _import_unique_id(row) in known)

        # Awaited sequentially - see the matching comment in async_step_import_csv
        # on why fire-and-forget (async_create_task) here would race the
        # unique_id dedup check, letting re-running this same import create
        # duplicates instead of updating the existing entries.
        for row in rows:
            await self.hass.config_entries.flow.async_init(
                DOMAIN, context={"source": SOURCE_IMPORT}, data=row
            )
        return self.async_abort(
            reason=(
                "market_import_started"
                if is_market(self._holiday_country)
                else "holiday_import_started"
            ),
            description_placeholders={
                "count": str(len(rows)),
                "new": str(len(rows) - updated),
                "updated": str(updated),
                "country": country,
            },
        )

    async def async_step_remove_holidays(self, user_input=None):
        """Bulk-remove previously imported holidays, grouped by the country
        (+subdivision) they came from - so removing "Germany (Bavaria)"
        doesn't also remove an unrelated "United States" import, but you're
        not stuck deleting a dozen entries by hand either.
        """
        return await self._async_remove_imported(TYPE_HOLIDAY, "remove_holidays", user_input)

    async def async_step_remove_markets(self, user_input=None):
        """The same for a stock exchange's days, one batch per market."""
        return await self._async_remove_imported(TYPE_MARKET, "remove_markets", user_input)

    async def _async_remove_imported(self, event_type: str, step_id: str, user_input):
        market = event_type == TYPE_MARKET
        holiday_entries = [
            entry
            for entry in self.hass.config_entries.async_entries(DOMAIN)
            if entry.data.get(CONF_EVENT_TYPE) == event_type
        ]
        if not holiday_entries:
            return self.async_abort(
                reason="no_markets_imported" if market else "no_holidays_imported"
            )

        groups: dict[tuple[str, str | None], list[ConfigEntry]] = {}
        for entry in holiday_entries:
            key = (entry.data[CONF_COUNTRY], entry.data.get(CONF_SUBDIVISION))
            groups.setdefault(key, []).append(entry)

        def _batch_value(country: str, subdivision: str | None) -> str:
            return f"{country}|{subdivision or ''}"

        # Country/subdivision codes and counts are language-neutral (ISO
        # codes and numbers, not natural-language text) - no translation
        # needed for these option labels. The one thing that *would* need
        # translating, an "all of them" choice, is instead its own proper
        # boolean field below (data.remove_all) so it goes through the
        # normal, correctly-viewer-language-translated schema mechanism,
        # rather than a hand-built string with no reliable way to know the
        # viewing user's language from inside a config/options flow.
        # Spelled out ("US (California) - 12", not "US (CA) - 12") to match
        # the import picker and the card's own region filter. Resolved in an
        # executor because the alias table comes from the holidays library,
        # which reads its data files on first use.
        ordered = sorted(groups.items(), key=lambda item: (item[0][0], item[0][1] or ""))

        def _labels() -> list[str]:
            labels = []
            for (country, subdivision), entries in ordered:
                region = subdivision_name(country, subdivision) or subdivision
                labels.append(
                    holiday_source_label(country)
                    + (f" ({region})" if region else "")
                    + f" - {len(entries)}"
                )
            return labels

        batch_options = [
            {"value": _batch_value(country, subdivision), "label": label}
            for ((country, subdivision), _entries), label in zip(
                ordered, await self.hass.async_add_executor_job(_labels)
            )
        ]

        errors: dict[str, str] = {}
        if user_input is not None:
            if user_input.get("remove_all"):
                to_remove = holiday_entries
            else:
                # A list since batches became multi-select; an older
                # single-value payload still normalises to the same shape.
                picked = user_input.get("batch") or []
                choices = list(picked) if isinstance(picked, list) else [picked]
                to_remove = []
                for choice in choices:
                    country, _sep, subdivision = choice.partition("|")
                    to_remove.extend(groups.get((country, subdivision or None), []))

            if not to_remove:
                errors["base"] = "no_market_batch_selected" if market else "no_batch_selected"
            else:
                # Awaited sequentially for the same reason imports are - see
                # the comments on async_step_import_csv/_async_finish_holiday_import.
                for entry in to_remove:
                    await self.hass.config_entries.async_remove(entry.entry_id)
                return self.async_abort(
                    reason="markets_removed" if market else "holidays_removed",
                    description_placeholders={"count": str(len(to_remove))},
                )

        return self.async_show_form(
            step_id=step_id,
            data_schema=vol.Schema(
                {
                    vol.Optional("remove_all", default=False): selector({"boolean": {}}),
                    # Multi-select: removing several countries at once is the
                    # normal case once holidays from a handful of them have
                    # accumulated, and doing it one dialog per country is
                    # needless repetition.
                    vol.Optional("batch"): selector(
                        {"select": {"options": batch_options, "multiple": True}}
                    ),
                }
            ),
            errors=errors,
            description_placeholders={"total": str(len(holiday_entries))},
        )

    def _holiday_facts(self) -> dict[str, str]:
        """The read-only half of a holiday entry - what it is and when it
        falls - for the description text above both holiday screens. Shown as
        text rather than as disabled form fields, which config flows have no
        way to render: none of it is editable anyway, since a holiday's date
        comes from the `holidays` library per year rather than from the entry.
        """
        data = self.config_entry.data
        labels = self.hass.data.get(DOMAIN, {}).get(DATA_TYPE_LABELS, {})
        occurrence = next_holiday_occurrence(
            data[CONF_COUNTRY],
            data.get(CONF_SUBDIVISION),
            data[CONF_CATEGORY],
            data[CONF_HOLIDAY_KEY],
            date.today(),
            data.get(CONF_HOLIDAY_OBSERVED, False),
            **holiday_span_kwargs(data),
        )
        region = data[CONF_COUNTRY]
        if data.get(CONF_SUBDIVISION):
            region = f"{region} ({data[CONF_SUBDIVISION]})"
        # The name as it currently reads - the user's own wording if they have
        # set one for the import language, otherwise the library's.
        translations = data.get(CONF_NAME_TRANSLATIONS) or {}
        name = translations.get(ui_language(data.get(CONF_LANGUAGE)) or "")
        if not name and occurrence is not None:
            name = holiday_display_name(
                data[CONF_COUNTRY],
                data.get(CONF_SUBDIVISION),
                data[CONF_CATEGORY],
                data.get(CONF_LANGUAGE),
                occurrence.year,
                occurrence,
                data[CONF_HOLIDAY_KEY],
            )
        name = name or data.get(CONF_EVENT_NAME, "")
        # A market day reads as what it is and what for (see CONF_MARKET_STATUS).
        if data.get(CONF_EVENT_TYPE) == TYPE_MARKET and data.get(CONF_MARKET_STATUS):
            status = (data.get(CONF_STATUS_TRANSLATIONS) or {}).get(self.hass.config.language or "")
            name = f"{status or data[CONF_MARKET_STATUS]} ({market_reason(name)})"
        return {
            "name": name,
            "type": labels.get(data[CONF_EVENT_TYPE], data[CONF_EVENT_TYPE]),
            "date": occurrence.strftime("%d.%m.%Y") if occurrence else "-",
            "region": region,
            "category": data[CONF_CATEGORY],
        }

    async def async_step_holiday_menu(self, user_input=None):
        return self.async_show_menu(
            step_id="holiday_menu",
            menu_options=["holiday_settings", "holiday_names"],
            description_placeholders=self._holiday_facts(),
        )

    async def async_step_holiday_settings(self, user_input=None):
        """Everything about a holiday entry that is actually editable, which
        after removing the fields that can't apply is the icon alone.
        """
        entry = self.config_entry
        if user_input is not None:
            self.hass.config_entries.async_update_entry(
                entry, data={**entry.data, CONF_ICON: user_input.get(CONF_ICON) or ""}
            )
            self.hass.config_entries.async_schedule_reload(entry.entry_id)
            return self.async_create_entry(title="", data={})

        schema = vol.Schema(
            {
                # No default= - see the icon field in _event_schema.
                vol.Optional(
                    CONF_ICON,
                    description={"suggested_value": entry.data.get(CONF_ICON) or None},
                ): selector({"icon": {}})
            }
        )
        return self.async_show_form(
            step_id="holiday_settings",
            data_schema=schema,
            description_placeholders=self._holiday_facts(),
        )

    async def async_step_holiday_names(self, user_input=None):
        """Pick which language to write a name for - one language per pass,
        rather than fifteen text fields in one form.
        """
        if user_input is not None:
            self._name_language = user_input[CONF_LANGUAGE]
            return await self.async_step_holiday_name_edit()

        data = self.config_entry.data
        # Mapped across from the library's own code space - the entry's
        # language is something like "en_US", which is not one of the options
        # here and would make the form reject its own default (see
        # helpers.ui_language).
        schema = vol.Schema(
            {
                vol.Required(
                    CONF_LANGUAGE, default=ui_language(data.get(CONF_LANGUAGE)) or "en"
                ): selector(
                    {
                        "select": {
                            "options": list(NAME_TRANSLATION_LANGUAGES),
                            "mode": "dropdown",
                        }
                    }
                )
            }
        )
        return self.async_show_form(
            step_id="holiday_names",
            data_schema=schema,
            description_placeholders=self._holiday_facts(),
            # The name itself is asked on the next form.
            last_step=False,
        )

    async def async_step_holiday_name_edit(self, user_input=None):
        """The name for the language picked above. Pre-filled with whatever
        would be shown today - the user's own wording if they've set one,
        otherwise what the `holidays` library resolves for that language -
        so editing a wording the library got inconsistent is a one-field
        change. Clearing the field removes the override again.
        """
        entry = self.config_entry
        # Normally set by the picker step above; the fallback keeps a
        # directly-invoked step from failing rather than raising.
        language = (
            getattr(self, "_name_language", None) or ui_language(entry.data.get(CONF_LANGUAGE)) or "en"
        )
        data = entry.data
        market = data.get(CONF_EVENT_TYPE) == TYPE_MARKET
        # A market day has two things to word: its name, which is the
        # market's status, and its reason, the holiday it falls on - which is
        # what CONF_NAME_TRANSLATIONS holds for it (see CONF_STATUS_TRANSLATIONS).
        reason_key = FORM_REASON if market else CONF_EVENT_NAME
        translations = dict(data.get(CONF_NAME_TRANSLATIONS) or {})
        status_translations = dict(data.get(CONF_STATUS_TRANSLATIONS) or {})

        if user_input is not None:
            def _store(target: dict, value: str | None) -> None:
                value = (value or "").strip()
                if value:
                    target[language] = value
                else:
                    target.pop(language, None)

            _store(translations, user_input.get(reason_key))
            new_data = {**data, CONF_NAME_TRANSLATIONS: translations}
            if market:
                _store(status_translations, user_input.get(CONF_EVENT_NAME))
                new_data[CONF_STATUS_TRANSLATIONS] = status_translations
            self.hass.config_entries.async_update_entry(entry, data=new_data)
            self.hass.config_entries.async_schedule_reload(entry.entry_id)
            return self.async_create_entry(title="", data={})

        occurrence = next_holiday_occurrence(
            data[CONF_COUNTRY],
            data.get(CONF_SUBDIVISION),
            data[CONF_CATEGORY],
            data[CONF_HOLIDAY_KEY],
            date.today(),
            data.get(CONF_HOLIDAY_OBSERVED, False),
            **holiday_span_kwargs(data),
        )
        current = translations.get(language)
        if not current and occurrence is not None:
            # Only languages the country itself has names in produce anything
            # here; for the rest the field simply starts empty, which is the
            # case this whole feature exists for. The picked UI language has
            # to be mapped back into the library's own code space first.
            supported = _country_class(data[CONF_COUNTRY]).supported_languages
            lib_language = library_language(language, supported)
            if lib_language:
                current = await self.hass.async_add_executor_job(
                    holiday_display_name,
                    data[CONF_COUNTRY],
                    data.get(CONF_SUBDIVISION),
                    data[CONF_CATEGORY],
                    lib_language,
                    occurrence.year,
                    occurrence,
                    data[CONF_HOLIDAY_KEY],
                )

        if market:
            current = market_reason(current) if current else current
        fields: dict = {}
        if market:
            # Pre-filled the same way: the user's own wording, otherwise the
            # status as Annuals words it in that language.
            status = status_translations.get(language)
            if not status:
                labels = await async_market_status_labels(self.hass, language)
                parts = await self.hass.async_add_executor_job(
                    market_status,
                    data[CONF_COUNTRY],
                    data[CONF_CATEGORY],
                    data[CONF_HOLIDAY_KEY],
                    (occurrence or date.today()).year,
                )
                status = market_status_text(
                    labels, market_names().get(data[CONF_COUNTRY], data[CONF_COUNTRY]), parts
                )
            fields[vol.Optional(CONF_EVENT_NAME, description={"suggested_value": status})] = str
        fields[vol.Optional(reason_key, description={"suggested_value": current or ""})] = str
        schema = vol.Schema(fields)
        return self.async_show_form(
            step_id="holiday_name_edit",
            data_schema=schema,
            description_placeholders={**self._holiday_facts(), "language": language},
        )

    async def async_step_export_translations(self, user_input=None):
        """Download every hand-written holiday name as CSV - same one-click
        shape as async_step_export_csv above, pointing at the translations
        view instead.
        """
        csv_text, count = translations_csv_text(self.hass)
        if count == 0:
            return self.async_abort(reason="no_translations_to_export")
        download_url = async_sign_path(self.hass, EXPORT_TRANSLATIONS_URL, timedelta(minutes=5))
        return self.async_abort(
            reason="translations_exported",
            description_placeholders={"count": str(count), "csv": csv_text, "url": download_url},
        )

    async def async_step_import_translations(self, user_input=None):
        """Apply a translations CSV back onto the matching holiday entries.

        Matched on the holiday's own identity rather than on entry ids, so a
        file exported before a country was deleted and re-imported still
        lands (see helpers.translations_csv_text). Rows whose holiday isn't
        present are counted and reported rather than silently dropped - with
        several countries imported, a typo in a country or category code
        would otherwise look exactly like a successful import.
        """
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                text = await self.hass.async_add_executor_job(
                    _read_uploaded_text, self.hass, user_input["csv_file"]
                )
                rows = [_csv_cells(raw) for raw in _csv_reader(text)]
            # ValueError covers a stale upload id: process_uploaded_file
            # deletes the file once it has been read, so re-submitting the same
            # form - after a "no valid rows" error, or after a restart - hands
            # it an id that no longer exists. Without this the flow died with
            # "Unknown error occurred" instead of its own message. The ICS and
            # vCard steps have always caught it; these two had not.
            # UnicodeDecodeError is a ValueError, so it is covered too.
            except (OSError, ValueError, csv.Error):
                errors["base"] = "invalid_csv"
            else:
                # Every entry of an identity, not one of them: the parts of a
                # multi-day break - its start, its end, each of its days -
                # share one row in the file (see helpers.translations_csv_text),
                # and a name written there is the name of all of them.
                by_identity: dict[tuple, list[ConfigEntry]] = {}
                for entry in self.hass.config_entries.async_entries(DOMAIN):
                    if entry.data.get(CONF_EVENT_TYPE) in LIBRARY_TYPES:
                        by_identity.setdefault(holiday_identity(entry.data), []).append(entry)

                # Collected per entry first, so an entry with several
                # languages in the file is written once instead of once per
                # row - each write reloads that entry.
                updates: dict[str, dict[str, str]] = {}
                # A stock exchange day's own name, from the `status` column
                # (see helpers.TRANSLATIONS_CSV_COLUMNS).
                status_updates: dict[str, dict[str, str]] = {}
                unmatched = 0
                for row in rows:
                    language = ui_language((row.get("language") or "").strip())
                    name = (row.get("name") or "").strip()
                    status = (row.get("status") or "").strip()
                    if not language or not (name or status):
                        unmatched += 1
                        continue
                    identity = holiday_identity(
                        {
                            CONF_COUNTRY: row.get("country"),
                            CONF_SUBDIVISION: row.get("subdivision"),
                            CONF_CATEGORY: row.get("category"),
                            CONF_HOLIDAY_KEY: row.get("holiday_key"),
                            CONF_HOLIDAY_OBSERVED: (row.get("observed") or "").strip()
                            in ("1", "true", "True", "yes", "x"),
                        }
                    )
                    matched = by_identity.get(identity) or []
                    if not matched or (
                        status and not name and matched[0].data.get(CONF_EVENT_TYPE) != TYPE_MARKET
                    ):
                        unmatched += 1
                        continue
                    for entry in matched:
                        if name:
                            updates.setdefault(entry.entry_id, {})[language] = name
                        if status and entry.data.get(CONF_EVENT_TYPE) == TYPE_MARKET:
                            status_updates.setdefault(entry.entry_id, {})[language] = status

                if not updates and not status_updates:
                    errors["base"] = "no_valid_rows"
                else:
                    for entry_id in {*updates, *status_updates}:
                        entry = self.hass.config_entries.async_get_entry(entry_id)
                        new_data = {
                            **entry.data,
                            CONF_NAME_TRANSLATIONS: {
                                **(entry.data.get(CONF_NAME_TRANSLATIONS) or {}),
                                **updates.get(entry_id, {}),
                            },
                        }
                        if entry_id in status_updates:
                            new_data[CONF_STATUS_TRANSLATIONS] = {
                                **(entry.data.get(CONF_STATUS_TRANSLATIONS) or {}),
                                **status_updates[entry_id],
                            }
                        self.hass.config_entries.async_update_entry(entry, data=new_data)
                        self.hass.config_entries.async_schedule_reload(entry_id)
                    return self.async_abort(
                        reason="translations_imported",
                        description_placeholders={
                            "updated": str(len({*updates, *status_updates})),
                            "skipped": str(unmatched),
                        },
                    )

        return self.async_show_form(
            step_id="import_translations",
            data_schema=_csv_schema(),
            errors=errors,
        )

    async def async_step_hub_menu(self, user_input=None):
        # Icons are supplied here rather than baked into each translation
        # string, so every language renders them identically and adding/
        # changing an icon never requires touching all 16 translation files.
        return self.async_show_menu(
            step_id="hub_menu",
            menu_options=[
                "annual_settings",
                "import_events",
                "export_csv",
                "holiday_translations",
                "remove_events",
                "delete_all",
            ],
            description_placeholders={
                "icon_annual_settings": "⚙️",
                "icon_import_events": "📥",
                "icon_export_csv": "📤",
                "icon_holiday_translations": "🌐",
                "icon_remove_events": "🗑️",
                "icon_delete_all": "❌",
            },
        )

    async def async_step_holiday_translations(self, user_input=None):
        """One hub entry for both halves of the same job, rather than two
        top-level ones - same grouping as "Import events"/"Remove events".
        """
        return self.async_show_menu(
            step_id="holiday_translations",
            menu_options=["export_translations", "import_translations"],
        )

    async def async_step_import_events(self, user_input=None):
        """Single hub menu entry for every import source - routes to the
        existing, unchanged wizards (CSV imports directly; ICS and vCard go
        through their own multi-step review wizard; vCard branches once more
        into birthdays vs. other dates - see async_step_import_vcard_menu).
        """
        return self.async_show_menu(
            step_id="import_events",
            menu_options=[
                "import_csv",
                "import_ics",
                "import_vcard_menu",
                "import_holidays",
                "import_markets",
            ],
        )

    async def async_step_remove_events(self, user_input=None):
        """Single hub menu entry for every "remove imported X" action."""
        return self.async_show_menu(
            step_id="remove_events",
            menu_options=[
                "remove_ics_imports",
                "remove_vcard_imports",
                "remove_holidays",
                "remove_markets",
            ],
        )

    async def async_step_annual_settings(self, user_input=None):
        """Per-type "important" occurrence-number milestones (e.g. round
        birthdays, work anniversaries), plus the to-do lists feeding each
        sensor's "todo" attribute - all hub-level, so they apply to every
        event at once rather than being set per event.
        """
        if user_input is not None:
            # The form is split into two labelled sections (see the schema
            # below), so the payload arrives nested one level deep - flattened
            # straight back out here, since the stored option keys are
            # deliberately unchanged and existing entries must keep working
            # without a migration.
            important = user_input.get(_SECTION_IMPORTANT_EVENTS) or {}
            todo = user_input.get(_SECTION_TODO) or {}
            # Every field is always rendered (never conditionally hidden), so
            # a key missing from user_input means the user cleared that text
            # box - the frontend omits emptied optional string fields from
            # the payload rather than submitting "". Treating "missing" as
            # "" here (instead of falling back to the old stored value) is
            # what lets a field actually be cleared to disable that type.
            new_options = {
                **self.config_entry.options,
                **{
                    f"{CONF_IMPORTANT_THRESHOLDS}_{event_type}": important.get(
                        f"{CONF_IMPORTANT_THRESHOLDS}_{event_type}", ""
                    )
                    for event_type in MILESTONE_EVENT_TYPES
                },
                # Same "missing means cleared" reading as the fields above -
                # an emptied entity selector is omitted from the payload
                # rather than submitted as an empty list.
                CONF_TODO_LISTS: todo.get(CONF_TODO_LISTS, []),
            }
            # Commit the new options ourselves *before* scheduling reloads -
            # returning CREATE_ENTRY only applies "data" to config_entry.options
            # after this function returns, so scheduling the reloads first (as
            # this used to) would reload every event entry against the *old*
            # thresholds, leaving "important" unchanged until the next hourly
            # poll happened to run after the real options had landed.
            self.hass.config_entries.async_update_entry(self.config_entry, options=new_options)
            # Likewise before the reloads, and only after the options are
            # committed: this re-reads the selection to re-attach its
            # listener and rebuild the matches (see todo_match.py).
            async_setup_todo_tracking(self.hass)
            for entry in self.hass.config_entries.async_entries(DOMAIN):
                if not entry.data.get(CONF_HUB):
                    self.hass.config_entries.async_schedule_reload(entry.entry_id)
            # Still return the same data so the framework's own
            # options-overwrite (see above) is a no-op rather than reverting
            # anything - belt and suspenders, not required for correctness.
            return self.async_create_entry(title="", data=new_options)

        # Two sections rather than one flat list of fields: the milestone
        # thresholds and the to-do lists are unrelated settings that happen
        # to share this form, and each needs its own heading and explanation
        # right above the fields it describes. Both are left expanded -
        # they're the entire content of this step, so collapsing either would
        # hide the thing the user came here for.
        schema = vol.Schema(
            {
                vol.Required(_SECTION_IMPORTANT_EVENTS): section(
                    vol.Schema(
                        {
                            vol.Optional(
                                f"{CONF_IMPORTANT_THRESHOLDS}_{event_type}",
                                description={
                                    "suggested_value": self.config_entry.options.get(
                                        f"{CONF_IMPORTANT_THRESHOLDS}_{event_type}",
                                        DEFAULT_IMPORTANT_THRESHOLDS.get(event_type, ""),
                                    )
                                },
                            ): str
                            for event_type in MILESTONE_EVENT_TYPES
                        }
                    ),
                    {"collapsed": False},
                ),
                vol.Required(_SECTION_TODO): section(
                    vol.Schema(
                        {
                            vol.Optional(
                                CONF_TODO_LISTS,
                                description={
                                    "suggested_value": self.config_entry.options.get(
                                        CONF_TODO_LISTS, []
                                    )
                                },
                            ): selector({"entity": {"domain": "todo", "multiple": True}})
                        }
                    ),
                    {"collapsed": False},
                ),
            }
        )
        return self.async_show_form(step_id="annual_settings", data_schema=schema)

    async def async_step_delete_all(self, user_input=None):
        """Remove every Annuals config entry (all events plus the hub itself).

        Deletion is deferred via async_create_task so it runs after this flow
        (which belongs to the hub entry) has finished, instead of trying to
        unload the hub entry from within its own options flow.
        """
        entries = self.hass.config_entries.async_entries(DOMAIN)
        if user_input is not None:
            for entry in entries:
                self.hass.async_create_task(self.hass.config_entries.async_remove(entry.entry_id))
            return self.async_abort(reason="deleted_all")

        event_count = sum(1 for entry in entries if not entry.data.get(CONF_HUB))
        return self.async_show_form(
            step_id="delete_all",
            data_schema=vol.Schema({}),
            description_placeholders={"count": str(event_count)},
        )
