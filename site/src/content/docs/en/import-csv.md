---
title: "Importing a CSV file"
description: "The columns of the file, importing it again, and importing on a schedule."
---

Find the **"Annuals Settings" hub entry** under **Settings → Devices & Services → Annuals**, click **Configure**, and pick **"Import events" → "CSV"**. Import is useful for bringing in a whole contact list at once instead of adding events one by one.

The file needs a header row with these columns:

| Column | Required | Description |
|---|---|---|
| `name` | Yes | Whose event this is. |
| `type` | Yes | One of the internal English keys, not case-sensitive: `birthday`, `anniversary`, `name_day`, `wedding_anniversary`, `memorial`, `pet_birthday`, `work_anniversary`, `custom`, `one_time`. Always English, regardless of your language setting - translated labels aren't accepted here. |
| `day`, `month` | Yes | The recurring date. |
| `year` | No, except required for `one_time` | Leave empty if unknown - not allowed for `one_time` rows, see [Adding an event](../events/). |
| `icon` | No | An MDI icon name (e.g. `mdi:cake-variant`) to override the type's default. |
| `vip` | No | Accepts `1`/`true`/`yes`/`y`/`x` (case-insensitive) to mark the event VIP. Leave empty or omit the column otherwise. |
| `deceased` | No | Same values as `vip`, on `birthday`, `name_day`, `pet_birthday` and `wedding_anniversary`: a day of someone who has died - see [Days of people who have died](../special-days/#days-of-people-who-have-died). Ignored on every other type. |
| `last_name` | No | Kept separate from `name` - see [Adding an event](../events/). |
| `end_date` | No | `one_time` rows only - an ISO `YYYY-MM-DD` date after the row's own date, which makes it a multi-day event (see [Events that span several days](../one-time/#events-that-span-several-days)). |
| `nth`, `weekday` | No | `custom` rows only, and only both together - the recurrence rule described under [Dates that are a rule, not a day](../events/#dates-that-are-a-rule-not-a-day). `nth` is `1` to `4`, or `-1` for the last one in the month; `weekday` is `0` for Monday to `6` for Sunday. The row's own `month` is the month the rule applies to, and its `day` is then not read. |
| `person` | No | The seven yearly types only - a `person.*` entity id whose picture stands for the event, see [Adding an event](../events/). |
| `interval`, `interval_unit` | No | `custom` rows only, and only both together, and only with a `year` - the repeat interval described under [Dates that repeat every few months or years](../events/#dates-that-repeat-every-few-months-or-years). `interval` is a whole number, `interval_unit` is `months` or `years`. |
| `time`, `end_time` | No | `one_time` rows only - `HH:MM`, see [A time of day](../one-time/#a-time-of-day). `end_time` needs a `time`, and on a single-day row has to be after it. |
| `keep_after`, `keep_days` | No | `one_time` rows only - `keep_after`, with the same values as `vip`, keeps the event after it is over, `keep_days` is the number of days it then stays (empty: until you delete it), see [Keeping an event after its date](../one-time/#keeping-an-event-after-its-date). |

Keep every column even when a value is empty - a row with a missing trailing comma shifts the following values left. A row with a cell too many is read without it. The cells may be separated by commas, semicolons or tabs - whichever the header row uses - so a file saved by a spreadsheet that writes semicolons imports as it is.

```csv
name,type,day,month,year,icon,vip,last_name,end_date,nth,weekday,person,interval,interval_unit,time,end_time,deceased,keep_after,keep_days
Anna,birthday,12,4,1988,,,Miller,,,,person.anna,,,,,,,
Max,pet_birthday,3,9,2020,mdi:dog,,,,,,,,,,,,,
Acme Corp,work_anniversary,1,7,2015,,,,,,,,,,,,,,
Test Custom,custom,1,1,,mdi:test-tube,1,,,,,,,,,,,,
Family Vacation,one_time,15,7,2026,mdi:airplane,,,2026-07-29,,,,,,,,,,
Mothers Day,custom,1,5,,mdi:flower,,,,2,6,,,,,,,,
Dentist,custom,10,3,2026,mdi:tooth,,,,,,,6,months,,,,,
Concert,one_time,20,9,2026,mdi:music,,,,,,,,,20:00,22:30,,,
Moved In,one_time,1,3,2026,mdi:home,,,,,,,,,,,,1,
```

Re-importing the same CSV later - e.g. a centrally maintained file synced on a schedule - does not create duplicate events. Each row is matched against existing entries by type + day/month + name (not year or last_name, so correcting a wrong birth year or filling in a previously-missing last name still matches the same person); a match updates that event's data in place instead of adding a second one. The one exception is a row whose last name differs from the one the matching entry already has: Anna Miller and Anna Smith, both born on May 3, are two people and stay two events. This only applies to CSV-imported events - manually added events are never touched or matched by a later import.

For scheduled or automated imports (instead of clicking through the UI each time), call the **`annuals.import_csv`** action from an automation, script, or Settings → Tools → Actions. Same columns, same file-based dedup behavior as the import by hand. Provide the CSV either as inline text or as a path on the HA host:

**Import from a file path**

```yaml
action: annuals.import_csv
data:
  file_path: /config/annuals/contacts.csv
```

**Import from inline content**

```yaml
action: annuals.import_csv
data:
  content: |
    name,type,day,month,year,icon,vip,last_name
    Anna,birthday,12,4,1988,,,Miller
```

`file_path` must be inside a directory listed under `homeassistant: allowlist_external_dirs` in `configuration.yaml`. Combine this with a **time trigger** to keep a centrally maintained CSV in sync on a schedule, without any manual re-upload.
