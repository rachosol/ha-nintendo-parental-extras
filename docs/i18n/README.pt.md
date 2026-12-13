<p align="center"><img src="../../assets/logo.png" alt="Logo do Nintendo Switch parental controls extras" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <strong>Português</strong> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Adiciona **jogo em execução**, **jogo atual** (com o ícone oficial), **usuário
ativo** e **jogos de hoje** a cada console da integração oficial
[Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls)
do Home Assistant. Funciona com o **firmware original** do Nintendo Switch e do
Nintendo Switch 2: sem homebrew e sem nenhum app no console.

É a fonte de dados do modo de firmware original do
[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card).

## Como funciona

O serviço de controle parental da Nintendo informa, por console e por dia, os
minutos que cada usuário jogou e os minutos por jogo. Ele não diz qual jogo está
na tela neste momento. Esta integração compara cada novo relatório com o
anterior:

- Um jogo cujos minutos aumentaram **está sendo jogado**, pelo usuário cujos
  minutos aumentaram.
- Ele continua "em execução" por **15 minutos** após o último aumento, porque o
  console envia seu uso mais ou menos a cada 10 minutos enquanto é usado.
- O primeiro relatório após uma reinicialização e o primeiro relatório de um
  novo dia apenas definem a referência.

Ela lê os dados que a integração oficial **já tem em memória**: sem um segundo
login e sem chamadas extras à Nintendo. Por isso depende de detalhes internos da
integração oficial (`entry.runtime_data.api.devices`). Se uma versão futura do
Home Assistant mudá-los, a configuração para com uma mensagem clara no log e
nada mais é afetado.

## Entidades

Cada console da integração oficial recebe estas entidades, vinculadas ao mesmo
dispositivo:

| Entidade | Estado | Atributos |
|---|---|---|
| `binary_sensor.<console>_game_running` | `on` enquanto um jogo conhecido é jogado | — |
| `binary_sensor.<console>_in_use` | `on` enquanto o uso continua aumentando (qualquer software) | `last_activity` |
| `sensor.<console>_current_game` | Nome do jogo, ou `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; imagem = ícone do jogo |
| `sensor.<console>_current_game_id` | Title ID (16 dígitos hexadecimais), ou `none` | — |
| `sensor.<console>_last_game` | Último jogo visto (mantido após reinicializações) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | Apelido do usuário que está jogando, ou `none` | imagem = avatar do usuário |
| `sensor.<console>_games_today` | Número de jogos jogados hoje | `games`: lista de `application_id`, `name`, `image_url`, `minutes`, `players` (minutos por usuário) |

`<console>` é o nome do console no Home Assistant, por exemplo `switch_2`. Os
nomes das entidades são traduzidos (inglês, espanhol, português, francês,
alemão, italiano, chinês, japonês, coreano e russo).

## Instalação

Requisitos: Home Assistant 2026.12 ou posterior com a integração oficial
**Nintendo Switch parental controls** configurada.

1. No HACS (Marketplace), adicione `https://github.com/rachosol/ha-nintendo-parental-extras`
   como repositório personalizado do tipo **Integration** e depois instale-o.
   Instalação manual: copie `custom_components/nintendo_parental_extras` para o
   seu `config/custom_components/`.
2. Reinicie o Home Assistant.
3. **Configurações → Dispositivos e serviços → Adicionar integração → Nintendo
   Switch parental controls extras**. Não há nada para configurar.

## Limitações

- **Atraso.** Um jogo aparece quando o console envia seu uso (mais ou menos a
  cada 10 minutos durante o jogo), então pode levar até ~10 minutos para
  aparecer, e "em execução" termina até 15 minutos depois que o console para.
- **Sessões curtas** de menos de um minuto podem nunca aparecer.
- **Sem dados de hardware.** Bateria, temperatura ou volume não estão
  disponíveis no serviço da Nintendo.
- Só aparecem os consoles vinculados ao app de controle parental.

## Autor e licença

Feito por [rachosol](https://github.com/rachosol). Licença MIT, veja
[LICENSE](../../LICENSE). Sem afiliação com a Nintendo. "Nintendo Switch" é uma
marca registrada da Nintendo.
