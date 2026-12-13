<p align="center"><img src="../../assets/logo.png" alt="Nintendo Switch parental controls extras 标志" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <strong>简体中文</strong> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

为 Home Assistant 官方 [Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls) 集成中的每台主机添加 **游戏运行中**、**当前游戏**（带官方图标）、**当前用户** 和 **今日已玩游戏**。适用于 Nintendo Switch 和 Nintendo Switch 2 的 **原厂固件**：无需自制软件，主机上也无需安装任何应用。

它是 [nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card) 原厂固件模式的数据来源。

## 工作原理

任天堂的家长控制服务会按主机、按天报告每个用户的游玩分钟数以及每款游戏的分钟数，但不会告诉你此刻屏幕上正在运行哪款游戏。本集成会将每份新报告与上一份进行比较：

- 分钟数增加的游戏 **正在被游玩**，游玩者就是分钟数增加的那个用户。
- 在最后一次增加后，它会保持“运行中” **15 分钟**，因为主机在游玩期间大约每 10 分钟上传一次使用数据。
- 重启后的第一份报告以及新一天的第一份报告只用于设定基准。

它读取的是官方集成 **已经保存在内存中** 的数据：无需再次登录，也不会额外调用任天堂的服务。因此它依赖官方集成的内部实现（`entry.runtime_data.api.devices`）。如果未来的 Home Assistant 版本更改了这些内部实现，设置会停止并在日志中给出明确的提示，其他功能不受影响。

## 实体

官方集成中的每台主机都会获得以下实体，并归属于同一设备：

| 实体 | 状态 | 属性 |
|---|---|---|
| `binary_sensor.<console>_game_running` | 正在游玩已知游戏时为 `on` | — |
| `binary_sensor.<console>_in_use` | 使用时长持续增加时为 `on`（任何软件） | `last_activity` |
| `sensor.<console>_current_game` | 游戏名称，或 `none` | `application_id`、`image_url`、`player`、`player_image_url`、`last_activity`；图片 = 游戏图标 |
| `sensor.<console>_current_game_id` | Title ID（16 位十六进制数字），或 `none` | — |
| `sensor.<console>_last_game` | 最近一次看到的游戏（重启后保留） | `application_id`、`image_url`、`player`、`player_id`、`player_image_url`、`last_played` |
| `sensor.<console>_active_player` | 正在游玩的用户昵称，或 `none` | 图片 = 用户头像 |
| `sensor.<console>_games_today` | 今天玩过的游戏数量 | `games`：由 `application_id`、`name`、`image_url`、`minutes`、`players`（每个用户的分钟数）组成的列表 |

`<console>` 是主机在 Home Assistant 中的名称，例如 `switch_2`。实体名称已翻译（英语、西班牙语、葡萄牙语、法语、德语、意大利语、中文、日语、韩语和俄语）。

## 安装

要求：Home Assistant 2026.12 或更高版本，并已设置官方 **Nintendo Switch parental controls** 集成。

1. 在 HACS（Marketplace）中，将 `https://github.com/rachosol/ha-nintendo-parental-extras` 添加为类型为 **Integration** 的自定义存储库，然后安装。手动安装：将 `custom_components/nintendo_parental_extras` 复制到你的 `config/custom_components/` 中。
2. 重启 Home Assistant。
3. **设置 → 设备与服务 → 添加集成 → Nintendo Switch parental controls extras**。无需任何配置。

## 限制

- **延迟。** 游戏会在主机上传使用数据时出现（游玩期间大约每 10 分钟一次），因此最多可能需要约 10 分钟才会显示，而“运行中”会在主机停止后最多 15 分钟才结束。
- 不到一分钟的 **短时游玩** 可能永远不会显示。
- **没有硬件数据。** 任天堂的服务不提供电池、温度或音量信息。
- 只能看到已与家长控制应用关联的主机。

## 作者与许可证

由 [rachosol](https://github.com/rachosol) 制作。MIT 许可证，详见 [LICENSE](../../LICENSE)。与任天堂无关联。“Nintendo Switch”是任天堂的商标。
