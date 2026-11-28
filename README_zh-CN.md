<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 使用指南与案例

<a id="quick-start"></a>
## ⚡ 到底如何使用

1. 在 ComfyUI 安装或更新 BytePlus ModelArk 节点包，按节点说明配置新加坡区域的 ModelArk 账户。
2. 添加 **BytePlus Seed Audio 1.5** 节点，选择 **text to audio**。先输入一句台词，写明谁在说、说话的语气和速度，再按需补环境声、音效和音乐。
3. 把 **audio** 输出连到 **Preview Audio** 或 **Save Audio**，运行后先听这一段，再加更多输入。
4. 要指定音色时，上传有使用授权的参考音频，在提示词里用 `@audio1`、`@audio2` 对应角色。用图定角色时，上传一张角色图，再描述角色怎么说话。
5. 已有视频的话，用 **video to audio** 配一条新声轨，或用 **video translation** 翻配到目标语言。已有混音需要拆开时，用 **stem separation**。
6. 翻配时选目标语言，按需导出字幕。分轨时上传已有混音，写明要拆出人声、音乐还是音效。

可以先复制这条提示词

> A warm English voice says: "Welcome to creative sound."

[打开 BytePlus 节点说明](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [查看 Seed Audio 1.0 的全部 21 个案例](docs/seed-audio-1.0/README_zh-CN.md)

## 🍌 简介

Seed Audio 1.5 可以在一个场景里一起控制对白、环境声、音效和音乐。这里整理了上手步骤、参考输入、视频配音和可试听的公开案例。

## 📊 概览

- **3 个 Seed Audio 1.5 精选案例**. 覆盖首次生成、场景声音设计、配音和时间轴控制。
- 各案例附原始来源、作者、可操作的要点、证据类型及日期。

> [!NOTE]
> 案例分别呈现可以搭建的工作流和供试听的公开成品。

## 📑 目录

| 案例 | 可以尝试什么 |
|---|---|
| [案例 1: 在 ComfyUI 生成第一段音频](#seed-audio-1-5-case-1) | 将 Seed Audio 1.5 节点连到音频预览，先生成一句台词。 |
| [案例 2: 在 Pippit 设计海岸环境声](#seed-audio-1-5-case-2) | 在同一条提示词里分清海浪、风声和配乐的主次。 |
| [案例 3: 试听场景配音与时间轴广告](#seed-audio-1-5-case-3) | 分别试听配音片段和广告，关注人声、音效和音乐各在什么时间进入。 |

<a id="scene-audio"></a>
## 场景音频工作流

<a id="seed-audio-1-5-case-1"></a>
### 案例 1: [在 ComfyUI 生成第一段音频](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (作者 [@byteplus-sa](https://github.com/byteplus-sa))

**将 Seed Audio 1.5 节点连到音频预览，先生成一句台词。**

BytePlus 文档展示了文本生成音频的步骤，也说明了参考输入、视频翻译和分轨如何切换。

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### 案例 2: [在 Pippit 设计海岸环境声](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (作者 [@Pippit](https://www.pippit.ai/))

**在同一条提示词里分清海浪、风声和配乐的主次。**

Pippit 提供可播放的海岸示例和提示词，让海浪在前景，配乐保持克制。

[播放海岸场景](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*此日期为查阅日期，来源未标发布日期。*

---

<a id="seed-audio-1-5-case-3"></a>
### 案例 3: [试听场景配音与时间轴广告](https://popcraft.ai/models/seed-audio-1-5) (作者 [@Popcraft](https://popcraft.ai/))

**分别试听配音片段和广告，关注人声、音效和音乐各在什么时间进入。**

Popcraft 展示了两段成品。配音视频在画面上标明各声音层，广告则展示多个声音如何按时间推进。

[播放配音示例](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [播放带时间轴的广告](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*此日期为查阅日期，来源未标发布日期。*

---

## Seed Audio 1.0 历史案例

[查看 Seed Audio 1.0 的全部 21 个案例](docs/seed-audio-1.0/README_zh-CN.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_zh-CN.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_zh-CN.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_zh-CN.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_zh-CN.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_zh-CN.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_zh-CN.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_zh-CN.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_zh-CN.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_zh-CN.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_zh-CN.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_zh-CN.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_zh-CN.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_zh-CN.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_zh-CN.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_zh-CN.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_zh-CN.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_zh-CN.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_zh-CN.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_zh-CN.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_zh-CN.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_zh-CN.md#case-21)

## 相关仓库

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 致谢

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

若发现断链、署名错误或素材权利问题，请提交至 [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
