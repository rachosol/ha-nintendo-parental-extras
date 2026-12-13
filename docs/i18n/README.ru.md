<p align="center"><img src="../../assets/logo.png" alt="Логотип Nintendo Switch parental controls extras" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <strong>Русский</strong></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Добавляет **игра запущена**, **текущая игра** (с официальной иконкой),
**активный пользователь** и **игры за сегодня** к каждой консоли официальной
интеграции Home Assistant
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls).
Работает со **штатной прошивкой** Nintendo Switch и Nintendo Switch 2: без
homebrew и без приложений на консоли.

Это источник данных для режима штатной прошивки в
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## Как это работает

Сервис родительского контроля Nintendo сообщает по каждой консоли и за каждый
день, сколько минут играл каждый пользователь и сколько минут приходится на
каждую игру. Он не сообщает, какая игра на экране прямо сейчас. Эта интеграция
сравнивает каждый новый отчёт с предыдущим:

- Игра, у которой выросло число минут, **сейчас запущена**, и играет в неё тот
  пользователь, у которого выросло число минут.
- Она остаётся «запущенной» ещё **15 минут** после последнего роста, потому что
  консоль во время игры выгружает данные об использовании примерно каждые
  10 минут.
- Первый отчёт после перезапуска и первый отчёт нового дня только задают точку
  отсчёта.

Интеграция читает данные, которые официальная интеграция **уже держит в
памяти**: без повторного входа и без дополнительных запросов к Nintendo. Поэтому
она зависит от внутреннего устройства официальной интеграции
(`entry.runtime_data.api.devices`). Если будущая версия Home Assistant его
изменит, настройка остановится с понятным сообщением в журнале, и больше ничего
не пострадает.

## Сущности

Каждая консоль официальной интеграции получает следующие сущности, привязанные к
тому же устройству:

| Сущность | Состояние | Атрибуты |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on`, пока идёт известная игра | — |
| `binary_sensor.<console>_in_use` | `on`, пока использование продолжает расти (любое ПО) | `last_activity` |
| `sensor.<console>_current_game` | Название игры или `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; изображение = иконка игры |
| `sensor.<console>_current_game_id` | Title ID (16 шестнадцатеричных цифр) или `none` | — |
| `sensor.<console>_last_game` | Последняя замеченная игра (сохраняется после перезапуска) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Никнейм играющего пользователя или `none` | изображение = аватар пользователя |
| `sensor.<console>_games_today` | Число игр, сыгранных сегодня | `games`: список из `application_id`, `name`, `image_url`, `minutes`, `players` (минуты по пользователям) |

`<console>` — имя консоли в Home Assistant, например `switch_2`. Названия
сущностей переведены (английский, испанский, португальский, французский,
немецкий, итальянский, китайский, японский, корейский и русский).

## Установка

Требования: Home Assistant 2026.12 или новее с настроенной официальной
интеграцией **Nintendo Switch parental controls**.

1. В HACS (Marketplace) добавьте `https://github.com/rachosol/ha-nintendo-parental-extras`
   как пользовательский репозиторий типа **Integration**, затем установите его.
   Ручная установка: скопируйте `custom_components/nintendo_parental_extras` в
   свой `config/custom_components/`.
2. Перезапустите Home Assistant.
3. **Настройки → Устройства и службы → Добавить интеграцию → Nintendo Switch
   parental controls extras**. Настраивать ничего не нужно.

## Ограничения

- **Задержка.** Игра появляется, когда консоль выгружает данные об
  использовании (во время игры примерно каждые 10 минут), поэтому до её
  появления может пройти до ~10 минут, а состояние «запущена» заканчивается
  через 15 минут после того, как консоль перестала использоваться.
- **Короткие сеансы** меньше минуты могут вообще не отобразиться.
- **Нет данных об оборудовании.** Заряд батареи, температура и громкость
  недоступны в сервисе Nintendo.
- Видны только консоли, привязанные к приложению родительского контроля.

## Автор и лицензия

Автор — [rachosol](https://github.com/rachosol). Лицензия MIT, см.
[LICENSE](../../LICENSE). Не связано с Nintendo. «Nintendo Switch» — товарный
знак компании Nintendo.
