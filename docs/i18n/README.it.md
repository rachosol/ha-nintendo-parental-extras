<p align="center"><img src="../../assets/logo.png" alt="Logo di Nintendo Switch parental controls extras" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <strong>Italiano</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Aggiunge **gioco in corso**, **gioco attuale** (con la sua icona ufficiale),
**utente attivo** e **giochi di oggi** a ogni console dell'integrazione
ufficiale
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls)
di Home Assistant. Funziona con il **firmware originale** di Nintendo Switch e
Nintendo Switch 2: niente homebrew, nessuna app sulla console.

È la fonte dei dati per la modalità firmware originale di
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## Come funziona

Il servizio di filtro famiglia di Nintendo riporta, per console e per giorno, i
minuti giocati da ciascun utente e i minuti per gioco. Non dice quale gioco è
sullo schermo in questo momento. Questa integrazione confronta ogni nuovo
rapporto con il precedente:

- Un gioco i cui minuti sono aumentati **è in uso**, da parte dell'utente i cui
  minuti sono aumentati.
- Resta "in corso" per **15 minuti** dopo l'ultimo aumento, perché la console
  invia il suo utilizzo circa ogni 10 minuti mentre si gioca.
- Il primo rapporto dopo un riavvio e il primo rapporto di un nuovo giorno
  servono solo a fissare il riferimento.

Legge i dati che l'integrazione ufficiale **ha già in memoria**: nessun secondo
accesso, nessuna chiamata in più a Nintendo. Per questo dipende dai dettagli
interni dell'integrazione ufficiale (`entry.runtime_data.api.devices`). Se una
futura versione di Home Assistant li modifica, la configurazione si ferma con un
messaggio chiaro nel log e nient'altro ne risente.

## Entità

Ogni console dell'integrazione ufficiale riceve queste entità, collegate allo
stesso dispositivo:

| Entità | Stato | Attributi |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on` mentre si gioca a un gioco noto | — |
| `binary_sensor.<console>_in_use` | `on` finché l'utilizzo continua a salire (qualsiasi software) | `last_activity` |
| `sensor.<console>_current_game` | Nome del gioco, oppure `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; immagine = icona del gioco |
| `sensor.<console>_current_game_id` | Title ID (16 cifre esadecimali), oppure `none` | — |
| `sensor.<console>_last_game` | Ultimo gioco visto (mantenuto dopo i riavvii) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Soprannome dell'utente che sta giocando, oppure `none` | immagine = avatar dell'utente |
| `sensor.<console>_games_today` | Numero di giochi giocati oggi | `games`: elenco di `application_id`, `name`, `image_url`, `minutes`, `players` (minuti per utente) |

`<console>` è il nome della console in Home Assistant, per esempio `switch_2`.
I nomi delle entità sono tradotti (inglese, spagnolo, portoghese, francese,
tedesco, italiano, cinese, giapponese, coreano e russo).

## Installazione

Requisiti: Home Assistant 2026.12 o successivo con l'integrazione ufficiale
**Nintendo Switch parental controls** configurata.

1. In HACS (Marketplace), aggiungi `https://github.com/rachosol/ha-nintendo-parental-extras`
   come repository personalizzato di tipo **Integration**, poi installalo.
   Installazione manuale: copia `custom_components/nintendo_parental_extras` nella
   tua `config/custom_components/`.
2. Riavvia Home Assistant.
3. **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Nintendo
   Switch parental controls extras**. Non c'è nulla da configurare.

## Limiti

- **Ritardo.** Un gioco compare quando la console invia il suo utilizzo (circa
  ogni 10 minuti mentre si gioca), quindi possono servire fino a ~10 minuti
  perché appaia, e "in corso" termina fino a 15 minuti dopo che la console si è
  fermata.
- Le **sessioni brevi**, di meno di un minuto, potrebbero non comparire mai.
- **Nessun dato hardware.** Batteria, temperatura o volume non sono disponibili
  dal servizio di Nintendo.
- Si vedono solo le console collegate all'app del filtro famiglia.

## Autore e licenza

Realizzato da [rachosol](https://github.com/rachosol). Licenza MIT, vedi
[LICENSE](../../LICENSE). Non affiliato a Nintendo. "Nintendo Switch" è un
marchio di Nintendo.
