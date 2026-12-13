<p align="center"><img src="assets/logo.png" alt="Nintendo Switch parental controls extras logo" width="96"></p>

# Nintendo Switch parental controls extras

<p><strong>English</strong> · <a href="docs/i18n/README.es.md">Español</a> · <a href="docs/i18n/README.pt.md">Português</a> · <a href="docs/i18n/README.fr.md">Français</a> · <a href="docs/i18n/README.de.md">Deutsch</a> · <a href="docs/i18n/README.it.md">Italiano</a> · <a href="docs/i18n/README.zh-CN.md">简体中文</a> · <a href="docs/i18n/README.ja.md">日本語</a> · <a href="docs/i18n/README.ko.md">한국어</a> · <a href="docs/i18n/README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](LICENSE)

Adds **game running**, **current game** (with its official icon), **active
user** and **games played today** to every console of Home Assistant's official
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls)
integration. It works with the **stock firmware** of Nintendo Switch and
Nintendo Switch 2: no homebrew, no app on the console.

It is the data source for the stock-firmware mode of
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## How it works

Nintendo's parental controls service reports, per console and per day, the
minutes each user played and the minutes per game. It does not say which game is
on screen right now. This integration compares each new report with the previous
one:

- A game whose minutes went up **is being played**, by the user whose minutes
  went up.
- It stays "running" for **15 minutes** after the last increase, because the
  console uploads its usage about every 10 minutes while it is played.
- The first report after a restart and the first report of a new day only set
  the baseline.

It reads the data the official integration **already holds in memory**: no
second login, no extra calls to Nintendo. Because of that it depends on the
official integration's internals (`entry.runtime_data.api.devices`). If a future
Home Assistant version changes them, setup stops with a clear log message and
nothing else is affected.

## Entities

Each console of the official integration gets these entities, attached to the
same device:

| Entity | State | Attributes |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on` while a known game is played | — |
| `binary_sensor.<console>_in_use` | `on` while the usage keeps going up (any software) | `last_activity` |
| `sensor.<console>_current_game` | Game name, or `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; picture = game icon |
| `sensor.<console>_current_game_id` | Title ID (16 hex digits), or `none` | — |
| `sensor.<console>_last_game` | Last game seen (kept across restarts) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Nickname of the user playing, or `none` | picture = user avatar |
| `sensor.<console>_games_today` | Number of games played today | `games`: list of `application_id`, `name`, `image_url`, `minutes`, `players` (minutes per user) |

`<console>` is the console name in Home Assistant, for example `switch_2`. Entity
names are translated (English, Spanish, Portuguese, French, German, Italian,
Chinese, Japanese, Korean and Russian).

## Installation

Requirements: Home Assistant 2026.12 or later with the official **Nintendo Switch
parental controls** integration set up.

1. In HACS (Marketplace), add `https://github.com/rachosol/ha-nintendo-parental-extras`
   as a custom repository of type **Integration**, then install it. Manual
   install: copy `custom_components/nintendo_parental_extras` into your
   `config/custom_components/`.
2. Restart Home Assistant.
3. **Settings → Devices & services → Add integration → Nintendo Switch parental
   controls extras**. There is nothing to configure.

## Limits

- **Delay.** A game appears when the console uploads its usage (about every
  10 minutes while playing), so it can take up to ~10 minutes to show, and
  "running" ends up to 15 minutes after the console stops.
- **Short sessions** of less than one minute may never show.
- **No hardware data.** Battery, temperature or volume are not available from
  Nintendo's service.
- Only consoles linked to the parental controls app are seen.

## Author & License

Made by [rachosol](https://github.com/rachosol). MIT license, see
[LICENSE](LICENSE). Not affiliated with Nintendo. "Nintendo Switch" is a
trademark of Nintendo.
