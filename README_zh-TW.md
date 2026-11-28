<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 使用指南與案例

<a id="quick-start"></a>
## ⚡ 如何實際使用

1. 在 ComfyUI 安裝或更新 BytePlus ModelArk 節點套件，依節點說明設定新加坡區域的 ModelArk 帳戶。
2. 加入 **BytePlus Seed Audio 1.5** 節點，選擇 **text to audio**。先寫一句台詞，描述說話者的聲音和語氣，再依需要加入環境音、音效或音樂。
3. 把 **audio** 輸出連到 **Preview Audio** 或 **Save Audio**，執行後先試聽，再加入其他輸入。
4. 指定音色時，附上有使用授權的參考音訊，在提示詞裡以 `@audio1`、`@audio2` 對應角色。以圖作為參考時，附上一張角色圖並描述說話方式。
5. 已有影片時，可用 **video to audio** 製作新音軌，或用 **video translation** 配成目標語言。要拆解現成混音，請使用 **stem separation**。
6. 翻配時選目標語言，按需輸出字幕。分軌時附上混音並寫明要擷取的音軌。

可以先複製這段提示詞

> A warm English voice says: "Welcome to creative sound."

[開啟 BytePlus 節點說明](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [查看 Seed Audio 1.0 的全部 21 個案例](docs/seed-audio-1.0/README_zh-TW.md)

## 🍌 簡介

用 Seed Audio 1.5 在同個場景安排對白、環境音、音效與音樂。這裡整理了上手方式、參考輸入、影片配音和公開範例。

## 📊 概覽

- **3 個 Seed Audio 1.5 精選案例**. 涵蓋首次生成、場景聲音設計、配音和時間軸控制。
- 每個案例附原始來源、作者、操作重點、證據類型及日期。

> [!NOTE]
> 案例涵蓋可搭建的工作流程和可試聽的公開成品。

## 📑 目錄

| 案例 | 可以嘗試什麼 |
|---|---|
| [案例 1: 在 ComfyUI 生成第一段音訊](#seed-audio-1-5-case-1) | 將 Seed Audio 1.5 節點接到音訊預覽，先生成一句台詞。 |
| [案例 2: 在 Pippit 設計海岸環境音](#seed-audio-1-5-case-2) | 在同一段提示詞中安排海浪、風聲和音樂的主次。 |
| [案例 3: 試聽場景配音和時間軸廣告](#seed-audio-1-5-case-3) | 比較配音和廣告，聽清人聲、音效和音樂的進場時機。 |

<a id="scene-audio"></a>
## 場景音訊工作流程

<a id="seed-audio-1-5-case-1"></a>
### 案例 1: [在 ComfyUI 生成第一段音訊](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (作者 [@byteplus-sa](https://github.com/byteplus-sa))

**將 Seed Audio 1.5 節點接到音訊預覽，先生成一句台詞。**

BytePlus 示範如何以文字生成音訊，也說明參考輸入、影片翻譯和分軌的切換方式。

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### 案例 2: [在 Pippit 設計海岸環境音](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (作者 [@Pippit](https://www.pippit.ai/))

**在同一段提示詞中安排海浪、風聲和音樂的主次。**

Pippit 提供可播放的海岸範例及提示詞，將海浪留在前景，讓配樂輕輕襯托。

[播放海岸場景](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*此日期為查閱日期，來源未標註發布日期。*

---

<a id="seed-audio-1-5-case-3"></a>
### 案例 3: [試聽場景配音和時間軸廣告](https://popcraft.ai/models/seed-audio-1-5) (作者 [@Popcraft](https://popcraft.ai/))

**比較配音和廣告，聽清人聲、音效和音樂的進場時機。**

Popcraft 展示兩段成品。配音影片標註聲音層，廣告呈現多個聲音依時間推進的效果。

[播放配音範例](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [播放時間軸廣告](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*此日期為查閱日期，來源未標註發布日期。*

---

## Seed Audio 1.0 歷史案例

[查看 Seed Audio 1.0 的全部 21 個案例](docs/seed-audio-1.0/README_zh-TW.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_zh-TW.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_zh-TW.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_zh-TW.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_zh-TW.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_zh-TW.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_zh-TW.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_zh-TW.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_zh-TW.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_zh-TW.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_zh-TW.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_zh-TW.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_zh-TW.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_zh-TW.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_zh-TW.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_zh-TW.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_zh-TW.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_zh-TW.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_zh-TW.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_zh-TW.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_zh-TW.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_zh-TW.md#case-21)

## 相關儲存庫

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 致謝

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

若發現連結失效、署名有誤或權利問題，請回報至 [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
