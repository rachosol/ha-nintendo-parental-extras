<p align="center"><img src="../../assets/logo.png" alt="Nintendo Switch parental controls extras 로고" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <strong>한국어</strong> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Home Assistant 공식 [Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls) 통합구성요소의 모든 본체에 **게임 실행 중**, **현재 게임**(공식 아이콘 포함), **현재 사용자**, **오늘 플레이한 게임**을 추가합니다. Nintendo Switch와 Nintendo Switch 2의 **순정 펌웨어**에서 작동하며, 홈브류도 본체에 설치할 앱도 필요 없습니다.

[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card)의 순정 펌웨어 모드에 사용되는 데이터 소스입니다.

## 작동 방식

닌텐도의 자녀 보호 기능 서비스는 본체별, 날짜별로 각 사용자가 플레이한 시간(분)과 게임별 플레이 시간(분)을 보고합니다. 지금 화면에 어떤 게임이 실행 중인지는 알려 주지 않습니다. 이 통합구성요소는 새 보고서를 이전 보고서와 비교합니다.

- 플레이 시간이 늘어난 게임은 **플레이 중**이며, 플레이하는 사람은 플레이 시간이 늘어난 사용자입니다.
- 마지막으로 늘어난 뒤 **15분** 동안 "실행 중" 상태가 유지됩니다. 본체가 플레이 중에 약 10분마다 사용 기록을 업로드하기 때문입니다.
- 재시작 후 첫 보고서와 새로운 날의 첫 보고서는 기준값만 설정합니다.

공식 통합구성요소가 **이미 메모리에 가지고 있는** 데이터를 읽습니다. 두 번째 로그인도, 닌텐도에 대한 추가 호출도 없습니다. 그래서 공식 통합구성요소의 내부 구조(`entry.runtime_data.api.devices`)에 의존합니다. 향후 Home Assistant 버전에서 이것이 바뀌면 설정이 명확한 로그 메시지와 함께 중단되며, 다른 부분에는 영향을 주지 않습니다.

## 엔티티

공식 통합구성요소의 각 본체에는 같은 기기에 연결된 다음 엔티티가 추가됩니다.

| 엔티티 | 상태 | 속성 |
|---|---|---|
| `binary_sensor.<console>_game_running` | 알려진 게임을 플레이하는 동안 `on` | — |
| `binary_sensor.<console>_in_use` | 사용 시간이 계속 늘어나는 동안 `on`(모든 소프트웨어) | `last_activity` |
| `sensor.<console>_current_game` | 게임 이름 또는 `none` | `application_id`, `image_url`, `player`, `player_image_url`, `last_activity`; 사진 = 게임 아이콘 |
| `sensor.<console>_current_game_id` | Title ID(16자리 16진수) 또는 `none` | — |
| `sensor.<console>_last_game` | 마지막으로 확인된 게임(재시작 후에도 유지) | `application_id`, `image_url`, `player`, `player_id`, `player_image_url`, `last_played` |
| `sensor.<console>_active_player` | 플레이 중인 사용자의 닉네임 또는 `none` | 사진 = 사용자 아바타 |
| `sensor.<console>_games_today` | 오늘 플레이한 게임 수 | `games`: `application_id`, `name`, `image_url`, `minutes`, `players`(사용자별 분)로 이루어진 목록 |

`<console>`은 Home Assistant에서의 본체 이름입니다(예: `switch_2`). 엔티티 이름은 번역되어 있습니다(영어, 스페인어, 포르투갈어, 프랑스어, 독일어, 이탈리아어, 중국어, 일본어, 한국어, 러시아어).

## 설치

요구 사항: 공식 **Nintendo Switch parental controls** 통합구성요소가 설정된 Home Assistant 2026.12 이상.

1. HACS(Marketplace)에서 `https://github.com/rachosol/ha-nintendo-parental-extras`를 **Integration** 유형의 사용자 지정 저장소로 추가한 뒤 설치합니다. 수동 설치: `custom_components/nintendo_parental_extras`를 `config/custom_components/`에 복사합니다.
2. Home Assistant를 다시 시작합니다.
3. **설정 → 기기 및 서비스 → 통합구성요소 추가 → Nintendo Switch parental controls extras**. 설정할 항목은 없습니다.

## 제한 사항

- **지연.** 게임은 본체가 사용 기록을 업로드할 때 나타납니다(플레이 중 약 10분마다). 따라서 표시되기까지 최대 약 10분이 걸릴 수 있고, "실행 중"은 본체 사용이 끝난 뒤 최대 15분 후에 종료됩니다.
- 1분 미만의 **짧은 플레이**는 표시되지 않을 수 있습니다.
- **하드웨어 데이터 없음.** 배터리, 온도, 볼륨은 닌텐도 서비스에서 제공되지 않습니다.
- 자녀 보호 기능 앱에 연결된 본체만 표시됩니다.

## 제작자 및 라이선스

[rachosol](https://github.com/rachosol)이 만들었습니다. MIT 라이선스이며 [LICENSE](../../LICENSE)를 참고하세요. 닌텐도와 제휴 관계가 없습니다. "Nintendo Switch"는 닌텐도의 상표입니다.
