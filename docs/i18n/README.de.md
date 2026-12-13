<p align="center"><img src="../../assets/logo.png" alt="Logo von Nintendo Switch parental controls extras" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <strong>Deutsch</strong> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Ergänzt jede Konsole der offiziellen Home-Assistant-Integration
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls)
um **Spiel läuft**, **aktuelles Spiel** (mit offiziellem Symbol), **aktiver
Benutzer** und **heute gespielte Spiele**. Funktioniert mit der
**Original-Firmware** von Nintendo Switch und Nintendo Switch 2: kein Homebrew,
keine App auf der Konsole.

Sie ist die Datenquelle für den Original-Firmware-Modus von
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## Funktionsweise

Der Jugendschutzdienst von Nintendo meldet pro Konsole und Tag die Minuten, die
jeder Benutzer gespielt hat, und die Minuten pro Spiel. Er sagt nicht, welches
Spiel gerade auf dem Bildschirm läuft. Diese Integration vergleicht jeden neuen
Bericht mit dem vorherigen:

- Ein Spiel, dessen Minuten gestiegen sind, **wird gerade gespielt**, und zwar
  von dem Benutzer, dessen Minuten gestiegen sind.
- Es bleibt nach dem letzten Anstieg **15 Minuten** lang „laufend“, weil die
  Konsole ihre Nutzung beim Spielen etwa alle 10 Minuten hochlädt.
- Der erste Bericht nach einem Neustart und der erste Bericht eines neuen Tages
  legen nur den Ausgangswert fest.

Sie liest die Daten, die die offizielle Integration **bereits im Speicher hat**:
keine zweite Anmeldung, keine zusätzlichen Aufrufe bei Nintendo. Deshalb hängt
sie von Interna der offiziellen Integration ab
(`entry.runtime_data.api.devices`). Ändert eine künftige Home-Assistant-Version
diese, bricht die Einrichtung mit einer klaren Log-Meldung ab, und sonst ist
nichts betroffen.

## Entitäten

Jede Konsole der offiziellen Integration erhält diese Entitäten, die demselben
Gerät zugeordnet sind:

| Entität | Zustand | Attribute |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on`, solange ein bekanntes Spiel gespielt wird | — |
| `binary_sensor.<console>_in_use` | `on`, solange die Nutzung weiter steigt (beliebige Software) | `last_activity` |
| `sensor.<console>_current_game` | Name des Spiels oder `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; Bild = Spielsymbol |
| `sensor.<console>_current_game_id` | Title ID (16 Hexadezimalziffern) oder `none` | — |
| `sensor.<console>_last_game` | Zuletzt gesehenes Spiel (bleibt über Neustarts erhalten) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Spitzname des spielenden Benutzers oder `none` | Bild = Avatar des Benutzers |
| `sensor.<console>_games_today` | Anzahl der heute gespielten Spiele | `games`: Liste aus `application_id`, `name`, `image_url`, `minutes`, `players` (Minuten pro Benutzer) |

`<console>` ist der Name der Konsole in Home Assistant, zum Beispiel
`switch_2`. Die Namen der Entitäten sind übersetzt (Englisch, Spanisch,
Portugiesisch, Französisch, Deutsch, Italienisch, Chinesisch, Japanisch,
Koreanisch und Russisch).

## Installation

Voraussetzungen: Home Assistant 2026.12 oder neuer mit eingerichteter
offizieller Integration **Nintendo Switch parental controls**.

1. Füge in HACS (Marketplace) `https://github.com/rachosol/ha-nintendo-parental-extras`
   als benutzerdefiniertes Repository vom Typ **Integration** hinzu und
   installiere es anschließend. Manuelle Installation: Kopiere
   `custom_components/nintendo_parental_extras` in dein
   `config/custom_components/`.
2. Starte Home Assistant neu.
3. **Einstellungen → Geräte & Dienste → Integration hinzufügen → Nintendo Switch
   parental controls extras**. Es gibt nichts zu konfigurieren.

## Einschränkungen

- **Verzögerung.** Ein Spiel erscheint, sobald die Konsole ihre Nutzung
  hochlädt (beim Spielen etwa alle 10 Minuten). Es kann also bis zu
  ~10 Minuten dauern, bis es angezeigt wird, und „laufend“ endet bis zu
  15 Minuten, nachdem die Konsole aufgehört hat.
- **Kurze Sitzungen** von weniger als einer Minute erscheinen unter Umständen
  nie.
- **Keine Hardwaredaten.** Akku, Temperatur oder Lautstärke stellt der Dienst
  von Nintendo nicht bereit.
- Es werden nur Konsolen erfasst, die mit der Jugendschutz-App verknüpft sind.

## Autor & Lizenz

Erstellt von [rachosol](https://github.com/rachosol). MIT-Lizenz, siehe
[LICENSE](../../LICENSE). Nicht mit Nintendo verbunden. „Nintendo Switch“ ist
eine Marke von Nintendo.
