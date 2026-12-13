<p align="center"><img src="../../assets/logo.png" alt="Logo de Nintendo Switch parental controls extras" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <strong>Español</strong> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Añade **juego en curso**, **juego actual** (con su icono oficial), **usuario
activo** y **juegos de hoy** a cada consola de la integración oficial
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls)
de Home Assistant. Funciona con el **firmware original** de Nintendo Switch y
Nintendo Switch 2: sin homebrew y sin ninguna app en la consola.

Es la fuente de datos del modo de firmware original de
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## Cómo funciona

El servicio de control parental de Nintendo informa, por consola y por día, los
minutos que jugó cada usuario y los minutos por juego. No dice qué juego está en
pantalla en este momento. Esta integración compara cada informe nuevo con el
anterior:

- Un juego cuyos minutos subieron **se está jugando**, y lo juega el usuario
  cuyos minutos subieron.
- Sigue "en curso" durante **15 minutos** después del último aumento, porque la
  consola sube su uso más o menos cada 10 minutos mientras se juega.
- El primer informe después de un reinicio y el primer informe de un día nuevo
  solo fijan la referencia.

Lee los datos que la integración oficial **ya tiene en memoria**: sin un segundo
inicio de sesión y sin llamadas adicionales a Nintendo. Por eso depende de los
detalles internos de la integración oficial (`entry.runtime_data.api.devices`).
Si una versión futura de Home Assistant los cambia, la configuración se detiene
con un mensaje claro en el registro y nada más se ve afectado.

## Entidades

Cada consola de la integración oficial recibe estas entidades, asociadas al
mismo dispositivo:

| Entidad | Estado | Atributos |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on` mientras se juega un juego conocido | — |
| `binary_sensor.<console>_in_use` | `on` mientras el uso siga subiendo (cualquier software) | `last_activity` |
| `sensor.<console>_current_game` | Nombre del juego, o `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; imagen = icono del juego |
| `sensor.<console>_current_game_id` | Title ID (16 dígitos hexadecimales), o `none` | — |
| `sensor.<console>_last_game` | Último juego visto (se conserva tras reiniciar) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Apodo del usuario que está jugando, o `none` | imagen = avatar del usuario |
| `sensor.<console>_games_today` | Número de juegos jugados hoy | `games`: lista de `application_id`, `name`, `image_url`, `minutes`, `players` (minutos por usuario) |

`<console>` es el nombre de la consola en Home Assistant, por ejemplo
`switch_2`. Los nombres de las entidades están traducidos (inglés, español,
portugués, francés, alemán, italiano, chino, japonés, coreano y ruso).

## Instalación

Requisitos: Home Assistant 2026.12 o posterior con la integración oficial
**Nintendo Switch parental controls** configurada.

1. En HACS (Marketplace), agrega `https://github.com/rachosol/ha-nintendo-parental-extras`
   como repositorio personalizado de tipo **Integration** y luego instálalo.
   Instalación manual: copia `custom_components/nintendo_parental_extras` en tu
   `config/custom_components/`.
2. Reinicia Home Assistant.
3. **Ajustes → Dispositivos y servicios → Añadir integración → Nintendo Switch
   parental controls extras**. No hay nada que configurar.

## Límites

- **Retraso.** Un juego aparece cuando la consola sube su uso (más o menos cada
  10 minutos mientras se juega), así que puede tardar hasta ~10 minutos en
  mostrarse, y "en curso" termina hasta 15 minutos después de que la consola se
  detiene.
- Las **sesiones cortas** de menos de un minuto pueden no aparecer nunca.
- **Sin datos de hardware.** La batería, la temperatura o el volumen no están
  disponibles en el servicio de Nintendo.
- Solo se ven las consolas vinculadas a la app de control parental.

## Autor y licencia

Hecho por [rachosol](https://github.com/rachosol). Licencia MIT, consulta
[LICENSE](../../LICENSE). Sin afiliación con Nintendo. "Nintendo Switch" es una
marca comercial de Nintendo.
