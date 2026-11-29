<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 使い方と事例

<a id="quick-start"></a>
## ⚡ Seed Audio 1.5 の使い方

1. ComfyUI に BytePlus ModelArk ノードパックをインストールまたは更新し、ガイドに従って ModelArk アカウントのリージョンをシンガポールに設定します。
2. **BytePlus Seed Audio 1.5** を追加し、**text to audio** を選んで短いセリフを入力します。声と話し方を指定し、必要なら環境音、効果音、音楽を加えます。
3. **audio** を **Preview Audio** または **Save Audio** に接続して実行し、入力を増やす前に出力を試聴します。
4. 使用許可のある参照音声を添付して `@audio1`、`@audio2` のように指定します。画像を参照する場合は、人物画像を1枚添付して話し方を指定します。
5. 既存の映像に音を付けるには **video to audio**、別の言語へ吹き替えるには **video translation** を使います。ミックス済みの音声を分けるには **stem separation** を選びます。
6. 吹き替えでは対象言語を選び、必要に応じて字幕を指定します。ステム分離ではミックス済み音声を入力し、抽出するトラックを指定します。

最初に試すプロンプト

> A warm English voice says: "Welcome to creative sound."

[BytePlus のノードガイドを開く](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Seed Audio 1.0 の全21事例を見る](docs/seed-audio-1.0/README_ja.md)

## 🍌 はじめに

Seed Audio 1.5 では、セリフ、環境音、効果音、音楽をシーン単位で指定できます。初回の生成、参照素材、吹き替え、公開事例をまとめています。

## 📊 概要

- **3 件の Seed Audio 1.5 事例**. 初回の生成、音響演出、吹き替え、タイムコード指定を扱います。
- 各ケースに出典、作者、試し方、根拠の種類と日付を記載しています。

> [!NOTE]
> 実行手順が公開された連携事例と、音を確認できる作例を掲載しています。

## 📑 目次

| ケース | 試すこと |
|---|---|
| [ケース 1: ComfyUI で最初の音声を生成する](#seed-audio-1-5-case-1) | ノードを試聴用の出力に接続し、まず一言のセリフを生成します。 |
| [ケース 2: Pippit で海岸の音を演出する](#seed-audio-1-5-case-2) | 一つの指示で波、風、音楽の優先順位を決めます。 |
| [ケース 3: 吹き替えとタイムコード付き広告を試聴する](#seed-audio-1-5-case-3) | セリフ、効果音、音楽がどのタイミングで入るかを聞き比べます。 |

<a id="scene-audio"></a>
## シーン音声のワークフロー

<a id="seed-audio-1-5-case-1"></a>
### ケース 1: [ComfyUI で最初の音声を生成する](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (作者 [@byteplus-sa](https://github.com/byteplus-sa))

**ノードを試聴用の出力に接続し、まず一言のセリフを生成します。**

BytePlus はテキストからの生成と、参照入力、動画翻訳、ステム分離への切り替えを説明しています。

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### ケース 2: [Pippit で海岸の音を演出する](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (作者 [@Pippit](https://www.pippit.ai/))

**一つの指示で波、風、音楽の優先順位を決めます。**

Pippit では、波を前面に出した作例を、対応するプロンプトとともに公開しています。

[海岸の音を再生](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*確認日。参照元に公開日の記載はありません。*

---

<a id="seed-audio-1-5-case-3"></a>
### ケース 3: [吹き替えとタイムコード付き広告を試聴する](https://popcraft.ai/models/seed-audio-1-5) (作者 [@Popcraft](https://popcraft.ai/))

**セリフ、効果音、音楽がどのタイミングで入るかを聞き比べます。**

Popcraft は、音の層を画面に示す吹き替えと、複数の声や効果音を時間順に配した広告を紹介しています。

[吹き替えの例を再生](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [タイムコード付き広告の例を再生](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*確認日。参照元に公開日の記載はありません。*

---

## Seed Audio 1.0 のアーカイブ

[Seed Audio 1.0 の全21事例を見る](docs/seed-audio-1.0/README_ja.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_ja.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_ja.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_ja.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_ja.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_ja.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_ja.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_ja.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_ja.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_ja.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_ja.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_ja.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_ja.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_ja.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_ja.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_ja.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_ja.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_ja.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_ja.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_ja.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_ja.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_ja.md#case-21)

## 関連リポジトリ

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 謝辞

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

リンク切れ、誤ったクレジット、権利に関する連絡先は [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
