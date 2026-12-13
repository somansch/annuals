---
title: "Переменные CSS"
description: "Оформление сразу всех карточек Annuals."
---

Каждый цвет, размер и стиль шрифта, который можно задать в редакторе карточки, есть и как пользовательское свойство CSS, с цепочкой запасных значений, которая заканчивается переменными темы самого Home Assistant. Поэтому:

- Если оставить поле в редакторе карточки **пустым**, оно наследует значение от вашей **темы** (или любого собственного CSS), а не жёстко заданное.
- Значение, заданное в редакторе, переопределяет тему для этой одной карточки, как и любой другой параметр карточки.

Чтобы оформить сразу все карточки Annuals, задайте эти переменные в `styles` темы или глобально через `card-mod`/собственный CSS для `annuals-card`.

**Именование.** Каждая переменная читается как `--annuals-<scope>-<element>-<property>`:

| Часть | Значения |
| --- | --- |
| **scope** (область) | `card` (карточка в целом), `row` (всё в строке списка), `timeline` (собственные элементы макета Timeline), `status` (четыре цвета, общие для обоих макетов) |
| **element** (элемент) | собственное имя поля, записанное полностью, - `full-name-type-name`, `day-separator-label`, `vip-badge` |
| **property** (свойство) | `color`, `background-color`, `size`, `weight`, `style`, `transform`, `decoration`, `spacing`, `width`, `image`, `opacity`, `repeat` |

## Справочник

Если строка перечисляет свойства шрифта вместе (`-size` / `-weight` / …), каждое из них - отдельная переменная, например `--annuals-row-name-size` и `--annuals-row-name-weight`.

Столбец **С версии** читается так: **3.0.0** - именно это имя работает с 3.0.0; **3.0.0 · переименована** - переменная тогда уже была, но под другим именем, см. таблицы в разделе [Переход с 3.0.0](#переход-с-300); **3.1.0** - новая, раньше задавать было нечего. В строке с двумя версиями две половины появились в разное время, и внимательно читать стоит именно строки бейджей.

### Карточка

| Переменная | На что влияет | Запасное значение | С версии |
| --- | --- | --- | --- |
| `--annuals-card-title-color` | Цвет текста заголовка карточки | наследуется | 3.0.0 |
| `--annuals-card-title-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Шрифт заголовка карточки | `1.2em` / обычный | 3.0.0 · переименована |
| `--annuals-card-no-events-color` | [Строка при отсутствии событий](../card/) | `--secondary-text-color` | 3.1.0 |
| `--annuals-card-no-events-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Шрифт этой строки | наследуется / обычный | 3.1.0 |
| `--annuals-card-background-color` / `-image` / `-size` / `-repeat` / `-opacity` | Фон карточки | прозрачный / нет | 3.0.0 · переименована |
| `--annuals-card-nav-label-color` | Период на панели [навигации по календарю](../card-navigation/#навигация-по-календарю) | `--primary-text-color` | 3.3.0 |
| `--annuals-card-nav-label-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Шрифт этого периода | `12px` / `500` | 3.3.0 |
| `--annuals-card-nav-button-color` / `-background-color` | Стрелки, кнопки режима и кнопка календаря на панели | `--secondary-text-color` / `--secondary-background-color` | 3.3.0 |
| `--annuals-card-nav-button-height` | Высота и наименьшая ширина каждой кнопки на панели | `26px` | 3.3.0 |
| `--annuals-card-nav-button-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing` | Буква на кнопках «День», «Неделя», «Месяц» и «Год» | `11px` / `500` | 3.3.0 |
| `--annuals-card-nav-active-color` / `-background-color` | Выбранный режим и кнопка календаря, пока выбор даты в фокусе | `--text-primary-color` / `--primary-color` | 3.3.0 |
| `--annuals-card-add-button-color` / `--annuals-card-edit-button-color` / `--annuals-card-delete-button-color` | **+** рядом с заголовком, карандаш и корзина в строке ([Добавление, изменение и удаление с карточки](../card-navigation/#добавление-изменение-и-удаление-с-карточки)) | `--secondary-text-color` | 3.3.0 |
| `--annuals-card-add-button-hover-color` / `--annuals-card-edit-button-hover-color` / `--annuals-card-delete-button-hover-color` | Те же три, пока над ними указатель или на них клавиатура | `--primary-color`, для корзины `--error-color` | 3.3.0 |
| `--annuals-card-add-button-size` / `--annuals-card-edit-button-size` / `--annuals-card-delete-button-size` | Ширина и высота этих трёх; знак следует за ними | `28px` для **+**, `26px` для двух кнопок строки (`22px` в компактном или минимальном виде, `18px` в списке Timeline) | 3.3.0 |
| `--annuals-card-search-color` / `-background-color` / `-size` | [Поле поиска](../card-navigation/#поле-поиска) | `--primary-text-color` / `--secondary-background-color` / `12px` | 3.3.0 |

### Статус - общий для обоих макетов

| Переменная | На что влияет | Запасное значение | С версии |
| --- | --- | --- | --- |
| `--annuals-status-accent-color` | События без особого статуса | `--primary-text-color` | 3.0.0 · переименована |
| `--annuals-status-today-color` | Сегодняшние события | `--error-color` | 3.0.0 · переименована |
| `--annuals-status-soon-color` | События в пределах порога «скоро» | `--warning-color` | 3.0.0 · переименована |
| `--annuals-status-past-color` | Прошедшие события | `--secondary-text-color` | 3.1.0 |

### Строка - макет «Список»

| Переменная | На что влияет | Запасное значение | С версии |
| --- | --- | --- | --- |
| `--annuals-row-icon-color` | Один постоянный цвет для всех значков строк | цвет статуса самой строки | 3.1.0 |
| `--annuals-row-name-color` + шрифт | [Столбец «Имя»](../card-list/#столбцы-строки) | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-last-name-color` + шрифт | Столбец «Фамилия» | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-full-name-color` + шрифт | Столбец «Полное имя» | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-type-color` + шрифт | Столбец «Тип» | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-info-name-color` / `--annuals-row-info-type-color` + шрифты | Две строки внутри **Имя + тип** | наследуется / обычный | 3.1.0 |
| `--annuals-row-full-name-type-name-color` / `--annuals-row-full-name-type-type-color` + шрифты | Две строки внутри **Полное имя + тип** | наследуется / обычный | 3.1.0 |
| `--annuals-row-badge-color` / `--annuals-row-badge-background-color` + шрифт | Бейдж с номером события, текст и плашка | наследуется / `rgba(128, 128, 128, 0.25)` | 3.0.0 · переименована |
| `--annuals-row-when-color` + шрифт | Столбец «Обратный отсчёт» | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-date-color` + шрифт | [Столбец «Дата»](../card-settings/#формат-даты) | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-custom-text-color` + шрифт | [Столбец произвольного текста](../card-list/#столбцы-строки) | наследуется / обычный | 3.0.0 · переименована |
| `--annuals-row-date-block-weekday-color` / `-day-` / `-month-` + шрифты | Три строки [блока даты](../card-list/#столбцы-строки) | вторичный / основной / вторичный цвет текста | 3.1.0 |
| `--annuals-row-accent-bar-color` / `-width` | Столбец [Акцентная полоса](../card-list/#столбцы-строки) | собственный цвет строки / `3px` | 3.1.0 |
| `--annuals-row-calendar-color` + шрифт | Общее запасное значение для собственных полей [события внешнего календаря](../card-settings/#внешние-календари) | `--secondary-text-color` | 3.0.0 · переименована |
| `--annuals-row-calendar-time-color` / `-location-` / `-description-` + шрифты | Эти три поля, каждое отдельно | `--annuals-row-calendar-color` | 3.1.0 |
| `--annuals-row-highlight-past-color` / `-today-` / `-soon-` | Оттенок строки для каждого статуса | `--secondary-text-color` / цвет соответствующего статуса | 3.0.0 · переименована |
| `--annuals-row-vip-badge-color` / `-background-color` | Бейдж VIP - звезда и круг за ней | белый / `--error-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-important-badge-color` / `-background-color` | Бейдж Important - знак и круг | белый / `--annuals-status-soon-color` | 3.1.0 / 3.0.0 |
| `--annuals-row-todo-badge-color` / `-background-color` | Булавка [задачи](../card-settings/#задачи) - знак и круг | `--error-color` / прозрачный | 3.0.0 / 3.1.0 |
| `--annuals-row-day-separator-color` / `-width` / `-style` | Линия [разделителя дней](../card-list/#разделители-дней-недель-и-месяцев) | `--primary-text-color` / `1px` / точечная | 3.1.0 |
| `--annuals-row-week-separator-…` / `--annuals-row-month-separator-…` | Те же три, для каждого масштаба | пунктирная / сплошная | 3.1.0 |
| `--annuals-row-day-separator-label-color` / `-background-color` + шрифт | [Подпись](../card-list/#разделители-дней-недель-и-месяцев) этой линии и её плашка | `--primary-text-color` / фон карточки / `0.75em` | 3.1.0 |
| `--annuals-row-week-separator-label-…` / `--annuals-row-month-separator-label-…` | То же для каждого масштаба | как выше | 3.1.0 |

Ещё три карточка сама записывает в каждую строку, а не читает из темы; они указаны только для того, чтобы их могло прочитать правило `card-mod`: `--annuals-row-resolved-icon-color`, `--annuals-row-resolved-bar-color` и `--annuals-row-resolved-text-color` содержат то, что действительно получилось у этой строки после [всей цепочки](../card-design/#цвета-строк). Задавать их в теме бесполезно.

### Timeline

| Переменная | На что влияет | Запасное значение | С версии |
| --- | --- | --- | --- |
| `--annuals-timeline-header-color` + шрифт | Фраза в заголовке | наследуется / обычный | 3.0.0 |
| `--annuals-timeline-tooltip-color` + шрифт | Подсказка точки | `--secondary-text-color` / обычный | 3.0.0 |
| `--annuals-timeline-list-color` + шрифт | Раскрываемый список «Подробнее» | наследуется / обычный | 3.0.0 |
| `--annuals-timeline-button-color` + шрифт | Кнопка Подробнее / Ещё | `--secondary-text-color` / обычный | 3.0.0 |
| `--annuals-timeline-line-color` / `-width` / `-style` | Горизонтальная ось | `--divider-color` / `4px` / сплошная | 3.0.0 |
| `--annuals-timeline-divider-color` / `-width` / `-style` | Вертикальная линия между прошлым и будущим | `--divider-color` / `4px` / сплошная | 3.0.0 |
| `--annuals-timeline-vip-badge-color` / `--annuals-timeline-important-badge-color` / `--annuals-timeline-todo-badge-color` | Звезда VIP / знак Important / булавка [задачи](../card-settings/#задачи) - у точек, в заголовке и в списке «Подробнее» | `--error-color` / `--annuals-status-soon-color` / `--error-color` | 3.0.0 · переименована |

## Переход с 3.0.0

Все переменные перешли на новую схему имён, поэтому в теме, написанной для 3.0.0, имена Annuals нужно обновить. В конфигурации самой карточки ничего не изменилось, и ни одна карточка не выглядит иначе - только имена, к которым обращается тема или правило `card-mod`. Что это значит для вас:

| | |
| --- | --- |
| **83 имени не изменились** | все `--annuals-row-<field>-size` / `-weight` / `-style` / `-transform` / `-decoration` / `-spacing`, а также `--annuals-card-title-color` и четыре переменные текста и линий Timeline. Делать ничего не нужно. |
| **40 имён изменились** | перечислены ниже. |
| **125 имён новые** | отмечены *3.1.0* в [справочнике](#справочник). |

> **У двух из них изменилось значение, а не только написание.** В 3.0.0 `--annuals-vip-badge-color` и `--annuals-important-badge-color` окрашивали **круг** за бейджем, а символ на нём всегда был белым. В 3.1.0 обе половины разделены, и имя без `background` - это **символ**. Поэтому эти две должны стать `--annuals-row-vip-badge-background-color` и `--annuals-row-important-badge-background-color` - обратите внимание на **background** в середине. Если просто добавить область `row`, вы незаметно для себя окрасите другую половину. Бейджа задач это не касается: его `-color` всегда означал символ и означает его до сих пор.

**Все 40 переименований**

**Цвета статуса получили область `status`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-accent-color` | `--annuals-status-accent-color` |
| `--annuals-soon-color` | `--annuals-status-soon-color` |
| `--annuals-today-color` | `--annuals-status-today-color` |

**Собственный заголовок и фон карточки получили область `card`**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-bg-color` | `--annuals-card-background-color` |
| `--annuals-bg-image` | `--annuals-card-background-image` |
| `--annuals-bg-opacity` | `--annuals-card-background-opacity` |
| `--annuals-bg-repeat` | `--annuals-card-background-repeat` |
| `--annuals-bg-size` | `--annuals-card-background-size` |
| `--annuals-title-decoration` | `--annuals-card-title-decoration` |
| `--annuals-title-size` | `--annuals-card-title-size` |
| `--annuals-title-spacing` | `--annuals-card-title-spacing` |
| `--annuals-title-style` | `--annuals-card-title-style` |
| `--annuals-title-transform` | `--annuals-card-title-transform` |
| `--annuals-title-weight` | `--annuals-card-title-weight` |

**Поля строки получили область `row`, которая уже была у их свойств шрифта**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-badge-bg-color` | `--annuals-row-badge-background-color` |
| `--annuals-badge-color` | `--annuals-row-badge-color` |
| `--annuals-calendar-color` | `--annuals-row-calendar-color` |
| `--annuals-date-color` | `--annuals-row-date-color` |
| `--annuals-full-name-color` | `--annuals-row-full-name-color` |
| `--annuals-highlight-past-color` | `--annuals-row-highlight-past-color` |
| `--annuals-highlight-soon-color` | `--annuals-row-highlight-soon-color` |
| `--annuals-highlight-today-color` | `--annuals-row-highlight-today-color` |
| `--annuals-last-name-color` | `--annuals-row-last-name-color` |
| `--annuals-name-color` | `--annuals-row-name-color` |
| `--annuals-row-template` | `--annuals-row-grid-template` |
| `--annuals-row-text-decoration` | `--annuals-row-custom-text-decoration` |
| `--annuals-row-text-size` | `--annuals-row-custom-text-size` |
| `--annuals-row-text-spacing` | `--annuals-row-custom-text-spacing` |
| `--annuals-row-text-style` | `--annuals-row-custom-text-style` |
| `--annuals-row-text-transform` | `--annuals-row-custom-text-transform` |
| `--annuals-row-text-weight` | `--annuals-row-custom-text-weight` |
| `--annuals-text-color` | `--annuals-row-custom-text-color` |
| `--annuals-type-color` | `--annuals-row-type-color` |
| `--annuals-when-color` | `--annuals-row-when-color` |

**У бейджей Timeline макет теперь стоит впереди, как и у всех остальных переменных Timeline**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-timeline-color` | `--annuals-timeline-important-badge-color` |
| `--annuals-todo-badge-timeline-color` | `--annuals-timeline-todo-badge-color` |
| `--annuals-vip-badge-timeline-color` | `--annuals-timeline-vip-badge-color` |

**Две половины бейджа теперь названы по тому, что они окрашивают**

| 3.0.0 | 3.1.0 |
| --- | --- |
| `--annuals-important-badge-color` | `--annuals-row-important-badge-background-color` |
| `--annuals-todo-badge-color` | `--annuals-row-todo-badge-color` |
| `--annuals-vip-badge-color` | `--annuals-row-vip-badge-background-color` |
