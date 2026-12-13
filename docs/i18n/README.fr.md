<p align="center"><img src="../../assets/logo.png" alt="Logo de Nintendo Switch parental controls extras" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <strong>Français</strong> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Ajoute **jeu en cours**, **jeu actuel** (avec son icône officielle),
**utilisateur actif** et **jeux du jour** à chaque console de l'intégration
officielle
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls)
de Home Assistant. Elle fonctionne avec le **firmware d'origine** de la Nintendo
Switch et de la Nintendo Switch 2 : pas de homebrew, aucune application sur la
console.

C'est la source de données du mode firmware d'origine de
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## Fonctionnement

Le service de contrôle parental de Nintendo indique, par console et par jour,
les minutes jouées par chaque utilisateur et les minutes par jeu. Il ne dit pas
quel jeu est à l'écran en ce moment. Cette intégration compare chaque nouveau
rapport au précédent :

- Un jeu dont les minutes ont augmenté **est en train d'être joué**, par
  l'utilisateur dont les minutes ont augmenté.
- Il reste « en cours » pendant **15 minutes** après la dernière hausse, car la
  console envoie son utilisation environ toutes les 10 minutes pendant le jeu.
- Le premier rapport après un redémarrage et le premier rapport d'une nouvelle
  journée servent uniquement de référence.

Elle lit les données que l'intégration officielle **a déjà en mémoire** : pas de
seconde connexion, pas d'appels supplémentaires à Nintendo. De ce fait, elle
dépend du fonctionnement interne de l'intégration officielle
(`entry.runtime_data.api.devices`). Si une future version de Home Assistant le
modifie, la configuration s'arrête avec un message clair dans le journal et rien
d'autre n'est affecté.

## Entités

Chaque console de l'intégration officielle reçoit ces entités, rattachées au
même appareil :

| Entité | État | Attributs |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on` pendant qu'un jeu connu est joué | — |
| `binary_sensor.<console>_in_use` | `on` tant que l'utilisation continue d'augmenter (n'importe quel logiciel) | `last_activity` |
| `sensor.<console>_current_game` | Nom du jeu, ou `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity` ; image = icône du jeu |
| `sensor.<console>_current_game_id` | Title ID (16 chiffres hexadécimaux), ou `none` | — |
| `sensor.<console>_last_game` | Dernier jeu vu (conservé après un redémarrage) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Pseudo de l'utilisateur qui joue, ou `none` | image = avatar de l'utilisateur |
| `sensor.<console>_games_today` | Nombre de jeux joués aujourd'hui | `games` : liste de `application_id`, `name`, `image_url`, `minutes`, `players` (minutes par utilisateur) |

`<console>` est le nom de la console dans Home Assistant, par exemple
`switch_2`. Les noms des entités sont traduits (anglais, espagnol, portugais,
français, allemand, italien, chinois, japonais, coréen et russe).

## Installation

Prérequis : Home Assistant 2026.12 ou plus récent, avec l'intégration officielle
**Nintendo Switch parental controls** configurée.

1. Dans HACS (Marketplace), ajoutez `https://github.com/rachosol/ha-nintendo-parental-extras`
   comme dépôt personnalisé de type **Integration**, puis installez-le.
   Installation manuelle : copiez `custom_components/nintendo_parental_extras`
   dans votre `config/custom_components/`.
2. Redémarrez Home Assistant.
3. **Paramètres → Appareils et services → Ajouter une intégration → Nintendo
   Switch parental controls extras**. Il n'y a rien à configurer.

## Limites

- **Délai.** Un jeu apparaît quand la console envoie son utilisation (environ
  toutes les 10 minutes pendant le jeu) : il peut donc falloir jusqu'à
  ~10 minutes pour qu'il s'affiche, et « en cours » se termine jusqu'à
  15 minutes après l'arrêt de la console.
- Les **sessions courtes** de moins d'une minute peuvent ne jamais apparaître.
- **Aucune donnée matérielle.** La batterie, la température ou le volume ne sont
  pas fournis par le service de Nintendo.
- Seules les consoles liées à l'application de contrôle parental sont visibles.

## Auteur et licence

Réalisé par [rachosol](https://github.com/rachosol). Licence MIT, voir
[LICENSE](../../LICENSE). Non affilié à Nintendo. « Nintendo Switch » est une
marque commerciale de Nintendo.
