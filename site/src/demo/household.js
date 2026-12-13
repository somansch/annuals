// A made-up household for the demo: the sensors the integration would
// create for its events, in the shape sensor.py gives them, a to-do list
// and a family calendar. Every date is counted from today, so the card
// always has something coming up. Who lives there, and which country's
// holidays it keeps, follows the language Home Assistant speaks.
import { placeFor } from "./places.js";
import CALENDARS from "./holidays.json";
import WORDS from "./card-words.json";

export const SCENARIOS = ["birthday", "ordinary", "quiet"];
export const SOURCES = ["people", "holidays", "market", "one_time"];
export const HOUSEHOLD_DEFAULTS = {
  scenario: "birthday",
  people: true,
  holidays: true,
  market: false,
  one_time: true,
};

export const TODO_LIST = "todo.family";
export const CALENDAR = "calendar.family";

const TYPE_ICONS = {
  birthday: "mdi:cake-variant",
  anniversary: "mdi:calendar-star",
  name_day: "mdi:calendar-account",
  wedding_anniversary: "mdi:ring",
  memorial: "mdi:candle",
  pet_birthday: "mdi:paw",
  work_anniversary: "mdi:briefcase",
  custom: "mdi:calendar-heart",
  one_time: "mdi:timer-sand",
  holiday: "mdi:flag-variant",
  market: "mdi:chart-line",
};

// ------------------------------------------------------------------ dates

const DAY = 86400000;

export function today() {
  const now = new Date();
  return new Date(now.getFullYear(), now.getMonth(), now.getDate());
}

function addDays(date, days) {
  return new Date(date.getFullYear(), date.getMonth(), date.getDate() + days);
}

function iso(date) {
  const pad = (n) => String(n).padStart(2, "0");
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
}

function daysBetween(from, to) {
  return Math.round((to.getTime() - from.getTime()) / DAY);
}

// The nth weekday of a month; weekday as Home Assistant counts it, Monday
// is 0. nth -1 is the last one.
function nthWeekday(year, month, weekday, nth) {
  const js = (weekday + 1) % 7;
  if (nth === -1) {
    const last = new Date(year, month, 0);
    return addDays(last, -((last.getDay() - js + 7) % 7));
  }
  const first = new Date(year, month - 1, 1);
  return addDays(first, ((js - first.getDay() + 7) % 7) + (nth - 1) * 7);
}

// The first of a list of ISO dates on or after the day, and the last before it.
function around(dates, day) {
  const from = iso(day);
  return { next: dates.find((date) => date >= from), previous: [...dates].reverse().find((date) => date < from) || null };
}

const fromIso = (text) => new Date(`${text}T00:00:00`);

// Entity ids as Home Assistant makes them: plain letters. A name in another
// script gets a number instead.
const ids = new Map();
function slug(text) {
  const plain = text
    .replace(/ł/gi, "l")
    .replace(/ø/gi, "o")
    .replace(/ı/g, "i")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "_")
    .replace(/^_|_$/g, "");
  if (/[a-z]/.test(plain)) return plain;
  if (!ids.has(text)) ids.set(text, ids.size + 1);
  return `event_${ids.get(text)}`;
}

function reminder(days, deceased) {
  if (deceased) return days === 0 ? "Would have been today" : days === 1 ? "Would have been tomorrow" : `Would have been in ${days} days`;
  return days === 0 ? "Today" : days === 1 ? "Tomorrow" : `in ${days} days`;
}

// A drawn portrait, so one event shows what a linked person looks like.
function portrait(ground) {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96" fill="${ground}"/><circle cx="48" cy="38" r="17" fill="#fff" fill-opacity=".9"/><path d="M14 96c2-22 16-32 34-32s32 10 34 32z" fill="#fff" fill-opacity=".9"/></svg>`;
  return `data:image/svg+xml,${encodeURIComponent(svg)}`;
}

// ------------------------------------------------------------------ the events

// People's days: [type, name, last name, days from today, which occurrence
// (null: no year entered), extras].
function peopleOf(place) {
  return [
    ["birthday", ...place.star, 3, 30, { star: true, vip: true, important: true, person: "person.star" }],
    ["birthday", ...place.grandpa, 8, 95, { deceased: true }],
    ["birthday", ...place.partner, 12, 41, {}],
    ["pet_birthday", place.pet, "", 19, 5, {}],
    ["wedding_anniversary", `${place.star[0]} & ${place.partner[0]}`, "", 26, 10, { important: true }],
    ["birthday", ...place.friend, 45, null, {}],
    ["work_anniversary", place.company, "", 61, 15, { important: true }],
    ["memorial", ...place.grandma, 78, 7, {}],
  ];
}

// Fills a market day's wording: "New York Stock Exchange closes at 1:00 PM".
function marketStatus(templates, exchange, kind, time, language) {
  let clock = "";
  if (time) {
    const [hour, minute, zone] = time;
    const minutes = String(minute).padStart(2, "0");
    clock = language === "en" ? `${hour % 12 || 12}:${minutes} ${hour >= 12 ? "PM" : "AM"}` : `${hour}:${minutes}`;
    if (zone) clock += ` ${zone}`;
  }
  return templates[kind].replace("{market}", exchange).replace("{time}", clock);
}

function sensor(entityId, days, friendlyName, icon, attributes, stamp) {
  return {
    entity_id: entityId,
    state: String(days),
    attributes: { ...attributes, unit_of_measurement: "days", icon, friendly_name: friendlyName },
    last_changed: stamp,
    last_updated: stamp,
  };
}

// The household as the settings have it: the states the card reads, and
// what answers its requests. `done` holds the to-do items ticked off on
// this page.
export function buildHousehold(settings, done = new Set(), language = "en") {
  const place = placeFor(language);
  const calendar = CALENDARS[language] || CALENDARS.en;
  const words = WORDS[language] || WORDS.en;
  const typeLabels = words.types;
  const day = today();
  const stamp = day.toISOString();
  const states = {};
  const libraryDates = {};
  const quiet = settings.scenario === "quiet";
  const shift = settings.scenario === "birthday" ? -3 : 0;
  const items = [];

  if (settings.people && !quiet) {
    for (const [type, name, lastName, offset, occurrence, extra] of peopleOf(place)) {
      const days = Math.max(offset + (extra.star ? shift : 0), 0);
      const date = addDays(day, days);
      const fullName = lastName ? `${name} ${lastName}` : name;
      const id = `sensor.annuals_${type}_${slug(name)}`;
      const attributes = {
        type,
        type_label: typeLabels[type],
        name,
        last_name: lastName,
        full_name: fullName,
        next_date: iso(date),
        occurrence_number: occurrence,
        day: date.getDate(),
        month: date.getMonth() + 1,
        year: occurrence == null ? null : date.getFullYear() - occurrence,
        vip: extra.vip === true,
        deceased: extra.deceased === true,
        important: extra.important === true,
        reminder_message: reminder(days, extra.deceased === true),
        todo: false,
      };
      if (extra.person) {
        attributes.person = extra.person;
        attributes.entity_picture = portrait("#00a1de");
      }
      states[id] = sensor(id, days, fullName, TYPE_ICONS[type], attributes, stamp);
      if (extra.star) items.push({ uid: "gift", summary: place.gift, description: "", due: iso(date) });
    }

    // Mother's Day: a custom event on a rule such as the second Sunday in
    // May, or on a fixed day. And a name day, where they are kept.
    const yearly = (type, name, icon, dateIn, extra) => {
      const date = [0, 1].map((more) => dateIn(day.getFullYear() + more)).find((found) => found >= day);
      const days = daysBetween(day, date);
      const id = `sensor.annuals_${type}_${slug(name)}`;
      states[id] = sensor(
        id,
        days,
        name,
        icon,
        {
          type,
          type_label: typeLabels[type],
          name,
          last_name: "",
          full_name: name,
          next_date: iso(date),
          occurrence_number: null,
          day: date.getDate(),
          month: date.getMonth() + 1,
          year: null,
          vip: false,
          deceased: false,
          important: false,
          reminder_message: reminder(days),
          todo: false,
          ...extra,
        },
        stamp,
      );
    };
    if (place.mother) {
      const [name, month, weekday, nth] = place.mother;
      if (nth == null) yearly("custom", name, "mdi:flower", (year) => new Date(year, month - 1, weekday), {});
      else yearly("custom", name, "mdi:flower", (year) => nthWeekday(year, month, weekday, nth), { day: 1, weekday, nth });
    }
    if (place.nameDay) {
      const [name, month, date] = place.nameDay;
      yearly("name_day", name, TYPE_ICONS.name_day, (year) => new Date(year, month - 1, date), {});
    }

    // A custom event that repeats every six months.
    const dentist = addDays(day, 33);
    const started = new Date(dentist.getFullYear() - 2, dentist.getMonth(), dentist.getDate());
    states["sensor.annuals_custom_appointment"] = sensor(
      "sensor.annuals_custom_appointment",
      33,
      place.dentist,
      "mdi:tooth",
      {
        type: "custom",
        type_label: typeLabels.custom,
        name: place.dentist,
        last_name: "",
        full_name: place.dentist,
        next_date: iso(dentist),
        occurrence_number: 4,
        day: started.getDate(),
        month: started.getMonth() + 1,
        year: started.getFullYear(),
        vip: false,
        deceased: false,
        important: false,
        reminder_message: reminder(33),
        todo: false,
        interval: 6,
        interval_unit: "months",
      },
      stamp,
    );
  }

  if (settings.one_time && !quiet) {
    const oneTime = (name, icon, offset, extra) => {
      const date = addDays(day, offset);
      const id = `sensor.annuals_one_time_${slug(name)}`;
      states[id] = sensor(
        id,
        offset,
        name,
        icon,
        {
          type: "one_time",
          type_label: typeLabels.one_time,
          name,
          last_name: "",
          full_name: name,
          next_date: iso(date),
          occurrence_number: null,
          day: date.getDate(),
          month: date.getMonth() + 1,
          year: date.getFullYear(),
          vip: false,
          deceased: false,
          important: false,
          reminder_message: reminder(offset),
          todo: false,
          ...extra(date),
        },
        stamp,
      );
      return date;
    };
    oneTime(place.concert, "mdi:music", 5, () => ({ time: "20:00", end_time: "22:30" }));
    const leave = oneTime(place.vacation, "mdi:airplane", 10, (date) => ({
      end_date: iso(addDays(date, 14)),
      days_until_end: 24,
      duration_days: 15,
      in_progress: false,
      reminder_message_end: reminder(24),
    }));
    items.push({ uid: "bags", summary: place.pack, description: "", due: iso(leave) });
  }

  if (settings.holidays && !quiet) {
    for (const [name, dates] of calendar.holidays) {
      const { next, previous } = around(dates, day);
      if (!next) continue;
      const days = daysBetween(day, fromIso(next));
      const id = `sensor.annuals_holiday_${calendar.country.toLowerCase()}_${slug(name)}`;
      libraryDates[id] = dates;
      states[id] = sensor(
        id,
        days,
        name,
        TYPE_ICONS.holiday,
        {
          type: "holiday",
          type_label: typeLabels.holiday,
          name,
          reason: null,
          next_date: next,
          previous_date: previous,
          occurrence_number: null,
          country: calendar.country,
          subdivision: "",
          subdivision_name: null,
          category: "public",
          break_part: null,
          holiday_key: name,
          vip: false,
          deceased: false,
          important: false,
          observed: false,
          name_translations: {},
          status_translations: null,
          reminder_message: reminder(days),
          todo: false,
        },
        stamp,
      );
    }
  }

  if (settings.market && !quiet) {
    for (const [reason, category, kind, time, dates] of calendar.market.days) {
      const { next, previous } = around(dates, day);
      if (!next) continue;
      const days = daysBetween(day, fromIso(next));
      const id = `sensor.annuals_market_${calendar.market.code.toLowerCase()}_${slug(reason)}_${kind}`;
      const status = marketStatus(words.market, place.exchange, kind, time, language);
      libraryDates[id] = dates;
      states[id] = sensor(
        id,
        days,
        `${status} (${reason})`,
        category === "public" ? "mdi:chart-line" : "mdi:clock-end",
        {
          type: "market",
          type_label: typeLabels.market,
          name: status,
          reason,
          next_date: next,
          previous_date: previous,
          occurrence_number: null,
          country: calendar.market.code,
          subdivision: "",
          subdivision_name: null,
          category,
          break_part: null,
          holiday_key: reason,
          vip: false,
          deceased: false,
          important: false,
          observed: false,
          name_translations: {},
          status_translations: {},
          reminder_message: reminder(days),
          todo: false,
        },
        stamp,
      );
    }
  }

  // What the editor's pickers offer: one to-do list, one calendar - and
  // Annuals' own calendars, which the card keeps out of that picker.
  const open = items.filter((item) => !done.has(item.uid));
  states[TODO_LIST] = {
    entity_id: TODO_LIST,
    state: String(open.length),
    attributes: { friendly_name: place.todo, icon: "mdi:clipboard-list", supported_features: 15 },
    last_changed: stamp,
    last_updated: stamp,
  };
  states[CALENDAR] = {
    entity_id: CALENDAR,
    state: "off",
    attributes: { friendly_name: place.calendar, icon: "mdi:calendar-account" },
    last_changed: stamp,
    last_updated: stamp,
  };
  states["calendar.annuals_birthday"] = {
    entity_id: "calendar.annuals_birthday",
    state: "off",
    attributes: { friendly_name: typeLabels.birthday, icon: "mdi:cake-variant" },
    last_changed: stamp,
    last_updated: stamp,
  };

  // The family calendar's entries, as Home Assistant's calendar API hands
  // them over: a date for a whole day, a date and time otherwise.
  const at = (offset, hours, minutes = 0) => {
    const date = addDays(day, offset);
    date.setHours(hours, minutes, 0, 0);
    return date.toISOString();
  };
  const appointments = quiet
    ? []
    : [
        { uid: "school", summary: place.school[0], start: at(2, 15), end: at(2, 16), location: place.school[1], description: "" },
        { uid: "dinner", summary: place.dinner[0], start: at(6, 19), end: at(6, 21, 30), location: place.dinner[1], description: "" },
        { uid: "ski", summary: place.trip[0], start: iso(addDays(day, 40)), end: iso(addDays(day, 44)), location: place.trip[1], description: "" },
      ];

  return {
    states,
    star: place.star[0],
    todoItems: (entityId) => (entityId === TODO_LIST ? open : []),
    calendarEvents(entityId, start, end) {
      if (entityId !== CALENDAR) return [];
      return appointments
        .filter((entry) => new Date(entry.end) > start && new Date(entry.start.length === 10 ? `${entry.start}T00:00:00` : entry.start) < end)
        .map((entry) =>
          entry.start.length === 10
            ? { ...entry, start: { date: entry.start }, end: { date: entry.end } }
            : { ...entry, start: { dateTime: entry.start }, end: { dateTime: entry.end } },
        );
    },
    // Where each holiday and market day falls in the years asked for.
    holidayDates(years) {
      const dates = {};
      for (const [id, all] of Object.entries(libraryDates)) dates[id] = all.filter((date) => years.includes(Number(date.slice(0, 4))));
      return { years, dates };
    },
  };
}
