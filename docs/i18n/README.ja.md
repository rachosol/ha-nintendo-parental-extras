<p align="center"><img src="../../assets/logo.png" alt="Nintendo Switch parental controls extras のロゴ" width="96"></p>

# Nintendo Switch parental controls extras

<p><a href="../../README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">简体中文</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a></p>

[![Validate](https://img.shields.io/github/actions/workflow/status/rachosol/ha-nintendo-parental-extras/validate.yml?branch=main&style=for-the-badge&label=Validate)](https://github.com/rachosol/ha-nintendo-parental-extras/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/rachosol/ha-nintendo-parental-extras?style=for-the-badge)](https://github.com/rachosol/ha-nintendo-parental-extras/releases)
[![HACS](https://img.shields.io/badge/HACS-custom-41BDF5?style=for-the-badge)](https://hacs.xyz)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=for-the-badge)](../../LICENSE)

Home Assistant 公式の [Nintendo Switch parental controls](https://www.home-assistant.io/integrations/nintendo_parental_controls) 統合の各本体に、**ゲーム実行中**、**現在のゲーム**（公式アイコン付き）、**プレイ中のユーザー**、**今日遊んだゲーム** を追加します。Nintendo Switch と Nintendo Switch 2 の **純正ファームウェア** で動作します。自作ソフト（homebrew）も、本体へのアプリのインストールも不要です。

[nintendo-switch-card](https://github.com/rachosol/nintendo-switch-card) の純正ファームウェアモードのデータソースです。

## 仕組み

任天堂のみまもり（ペアレンタルコントロール）サービスは、本体ごと・日ごとに、各ユーザーのプレイ時間（分）とゲームごとのプレイ時間（分）を報告します。いま画面に表示されているゲームが何かは報告しません。この統合は、新しいレポートを前回のレポートと比較します。

- プレイ時間が増えたゲームは **プレイ中** と判断され、プレイしているのはプレイ時間が増えたユーザーです。
- 最後に増えてから **15 分間** は「実行中」のままです。本体はプレイ中、およそ 10 分ごとに利用状況をアップロードするためです。
- 再起動後の最初のレポートと、新しい日の最初のレポートは、基準値を設定するだけです。

公式統合が **すでにメモリに保持している** データを読み取ります。二度目のログインも、任天堂への追加の通信もありません。そのため、公式統合の内部実装（`entry.runtime_data.api.devices`）に依存しています。将来の Home Assistant のバージョンでこれが変更された場合、セットアップはわかりやすいログメッセージを出して停止し、それ以外には影響しません。

## エンティティ

公式統合の各本体に、同じデバイスに紐付いた次のエンティティが追加されます。

| エンティティ | 状態 | 属性 |
|---|---|---|
| `binary_sensor.<console>_game_running` | 既知のゲームをプレイ中は `on` | — |
| `binary_sensor.<console>_in_use` | 利用時間が増え続けている間は `on`（ソフトの種類を問わない） | `last_activity` |
| `sensor.<console>_current_game` | ゲーム名、または `none` | `application_id`、`image_url`、`player`、`player_image_url`、`last_activity`。画像 = ゲームアイコン |
| `sensor.<console>_current_game_id` | Title ID（16 桁の 16 進数）、または `none` | — |
| `sensor.<console>_last_game` | 最後に確認されたゲーム（再起動後も保持） | `application_id`、`image_url`、`player`、`player_id`、`player_image_url`、`last_played` |
| `sensor.<console>_active_player` | プレイ中のユーザーのニックネーム、または `none` | 画像 = ユーザーのアバター |
| `sensor.<console>_games_today` | 今日遊んだゲームの数 | `games`：`application_id`、`name`、`image_url`、`minutes`、`players`（ユーザーごとの分数）のリスト |

`<console>` は Home Assistant での本体の名前です（例：`switch_2`）。エンティティ名は翻訳されています（英語、スペイン語、ポルトガル語、フランス語、ドイツ語、イタリア語、中国語、日本語、韓国語、ロシア語）。

## インストール

要件：Home Assistant 2026.12 以降で、公式の **Nintendo Switch parental controls** 統合が設定済みであること。

1. HACS（Marketplace）で `https://github.com/rachosol/ha-nintendo-parental-extras` をタイプ **Integration** のカスタムリポジトリとして追加し、インストールします。手動インストールの場合は、`custom_components/nintendo_parental_extras` を `config/custom_components/` にコピーします。
2. Home Assistant を再起動します。
3. **設定 → デバイスとサービス → 統合を追加 → Nintendo Switch parental controls extras**。設定項目はありません。

## 制限事項

- **遅延。** ゲームは本体が利用状況をアップロードした時点で表示されます（プレイ中はおよそ 10 分ごと）。そのため表示まで最大で約 10 分かかることがあり、「実行中」は本体の使用終了から最大 15 分後に終わります。
- 1 分未満の **短いプレイ** は表示されないことがあります。
- **ハードウェアのデータはありません。** バッテリー、温度、音量は任天堂のサービスから取得できません。
- みまもりアプリに連携している本体のみが対象です。

## 作者とライセンス

作者：[rachosol](https://github.com/rachosol)。MIT ライセンスです。詳しくは [LICENSE](../../LICENSE) を参照してください。任天堂とは関係ありません。「Nintendo Switch」は任天堂の商標です。
