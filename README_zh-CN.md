<div align="center">

<a href="https://evolink.ai/seed-audio-1-5?utm_source=github&amp;utm_medium=banner&amp;utm_campaign=awesome-seed-audio-1-5-usecases&amp;utm_content=readme_banner"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/cover-5x2-33c002fa9521889d.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![在 Playground 试用](https://img.shields.io/badge/%E5%9C%A8%20Playground%20%E8%AF%95%E7%94%A8-3e64ff)](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=badge&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=model_try#playground)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 使用指南与案例

> **到底如何使用**
>
> 1. 打开 EvoLink Playground，按手头的素材选择工作流。
> 2. 第一次生成语音时，粘贴快速开始里的短句，生成后试听。
> 3. 使用 API 或 MCP 时，按下方的 EvoLink 配置和请求示例操作。
>
> [快速开始](#quick-start) · [获取 API Key](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_use_key)

<a id="introduction"></a>
## 🍌 简介

从 EvoLink 文档和 MCP 准备第一条任务。下面会把一句台词逐步写成声音脚本，再说明什么时候该用视频翻配或音频分轨。

<a id="overview"></a>
## 📊 概览

Seed Audio 1.5 可以把对白、环境声、音效和配乐编排在一个场景里。按手头素材和想要的结果选模式。

| 模式 | 输入 | 输出 |
|---|---|---|
| [文生音频](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_scene) | 含完整台词的剧本，可选单张参考图或有授权的声音参考 | 一条场景混音 |
| [视频配声](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-to-audio?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_to_audio) | 一段视频，加上要新配的台词与音效说明 | 与画面匹配的声轨，可选带新声轨的视频和字幕 |
| [视频翻配](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-dubbing?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_dubbing) | 含中文或英文对白的视频与目标语言。用术语表或核准的目标语 SRT 控制措辞 | 翻配视频，可选字幕 |
| [音频分轨](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-audio-separation?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_separation) | 一条混音与所需音轨的描述 | 独立的对白、音效和音乐轨 |

**3 个 Seed Audio 1.5 精选案例.** 各案例附原始来源、作者、可操作的要点、证据类型及日期。

> [!NOTE]
> 案例分别呈现可以搭建的工作流和供试听的公开成品。

[如何写 Prompts](#how-to-write-prompts) · [查看 EvoLink 的 Seed Audio 1.5 介绍](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=landing_overview)

<a id="quick-start"></a>
## ⚡ 快速开始

先在 EvoLink Playground 试一段短旁白。下方 API 示例用来把现有混音拆成多条音轨。

[在 Playground 试用](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_playground#playground) · [获取 API Key](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=api_key)

**可以先复制这条提示词:**

```
A warm English-speaking narrator says: "The rain has finally stopped." Read only that line, slowly and clearly, with no music.
```

音轨分离 API 示例。设置 `EVOLINK_API_KEY`，并把示例地址换成可公开下载的 WAV 或 MP3 HTTPS 地址。

```bash
curl --fail-with-body --request POST https://api.evolink.ai/v1/audios/generations \
  -H "Authorization: Bearer $EVOLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "model": "seed-audio-1.5-audio-separation",
  "audio_urls": [
    "https://example.com/your-audio.wav"
  ],
  "prompt": "Separate the spoken voice, music, and other sounds. Keep all tracks time-aligned.",
  "format": "wav",
  "sample_rate": 44100
}'
```

`POST https://api.evolink.ai/v1/audios/generations`

把返回的任务 `id` 填入 `TASK_ID`。查询直到任务完成，再打开 `results` 里的音频链接。

```bash
TASK_ID='paste-task-id-here'
curl --fail-with-body "https://api.evolink.ai/v1/tasks/$TASK_ID" \
  -H "Authorization: Bearer $EVOLINK_API_KEY"
```

[打开 EvoLink 文档](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_docs) · [连接 EvoLink MCP](https://evolink.ai/mcp?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_mcp) · [阅读 EvoLink 首次使用教程](https://evolink.ai/blog/how-to-use-seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_task_guide)

<a id="how-to-write-prompts"></a>
## ✍️ 如何写 Prompts

按想要的控制精度选写法。下面三个例子用了同一个录音棚场景。

**1. 简单描述**

只有一个说话人时，说清谁在说、说什么，以及最重要的声音限制。

```
A calm English-speaking host says: "The studio is ready." Speak at a relaxed pace over quiet room tone. No music.
```

**2. 声音脚本**

多人对白要写清出场顺序、音色、语速和每层声音的主次。

```
Setting: a quiet recording studio.
Host, low and steady: "The studio is ready."
Guest, brighter and slightly quicker: "Let’s do one more take."
A chair scrapes between the lines. Keep the dialogue clear over the room tone.
```

**3. 时间轴声音脚本**

要贴画面时，用 [开始:结束] 写明动作声、对白和淡入淡出的时间，成片再逐段听。

```
[0.0:5.0] Quiet indoor room tone.
[0.3:0.7] A short latch click near the listener.
[1.0:2.8] A calm host says in English: "The studio is ready."
[2.0:5.0] Soft piano enters below the voice and fades out at the end. Read only the quoted dialogue.
```

**写清哪些声音信息**

- 角色声音。写明每个人的语言、声线、年龄感、情绪和语速。有参考音频时，明确第几段属于谁。
- 台词和非语言人声。只把要读的句子放进引号。把呼吸、轻笑和停顿单独写成表演指令。
- 环境和音效。写场景、声源、远近和强弱，交代声音因什么动作出现或变化。
- 配乐。交代乐器、情绪、何时进入或淡出。人声在前，配乐在后。
- 分轨。说明需要几轨，并让每一轨只保留指定的声音。

[查看分轨提示词指南](https://evolink.ai/blog/seed-audio-1-5-audio-separation-prompts?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=prompt_separation_guide)

[简介](#introduction) · [概览](#overview) · [如何写 Prompts](#how-to-write-prompts) · [场景音频工作流](#scene-audio) · [Seed Audio 1.0 案例](#seed-audio-1-0)

## 📑 目录

| 案例 | 分类 | 展示重点 | 类型 |
|---|---|---|---|
| [在 ComfyUI 生成第一段音频](#case-22) | 场景音频工作流 | 将 Seed Audio 1.5 节点连到音频预览，先生成一句台词。 | Integration |
| [在 Pippit 设计海岸环境声](#case-23) | 场景音频工作流 | 在同一条提示词里分清海浪、风声和配乐的主次。 | Demo |
| [试听场景配音与时间轴广告](#case-24) | 场景音频工作流 | 分别试听配音片段和广告，关注人声、音效和音乐各在什么时间进入。 | Demo |
| [用六人音频引导 Seedance 视频](#case-1) | Seed Audio 1.0 案例 | 构建音频优先的视频工作流：先用公开 Seed Audio prompt 生成六个角色对白和背景音效，再进入图像与 Seedance 视频生成。 | Tutorial |
| [多片段故事视频的音频规划](#case-2) | Seed Audio 1.0 案例 | 评估多片段故事视频中的 agentic soundscape 生成，并保留音效与画面动作仍可能不匹配的限制。 | Evaluation |
| [音频优先的 Seedance 参考工作流](#case-3) | Seed Audio 1.0 案例 | 采用官方三步流程：先生成 Seed-Audio，再创建关键视觉图，最后把音频和视觉一起作为 Seedance 2 reference-to-video 的参考。 | Tutorial |
| [带环境声的两分钟对白](#case-4) | Seed Audio 1.0 案例 | 用脚本格式编写音频剧 prompt，同时指定环境声、角色声音、背景音乐和逐句表演方向。 | Tutorial |
| [博物馆导览式场景对白](#case-5) | Seed Audio 1.0 案例 | 测试场景级对白推理：Seed-Audio 能从紧凑情境 prompt 中生成台词、表达方式和角色声音。 | Demo |
| [参考声音 MC 工作流](#case-6) | Seed Audio 1.0 案例 | 从参考素材生成固定 MC 声音，将音频切分后作为 Seedance 2.0 lip-sync 视频参考。 | Tutorial |
| [Claude MCP 旁白与多语言配音集成](#case-7) | Seed Audio 1.0 案例 | 通过 Higgsfield MCP 在 Claude 内完成旁白、声音克隆和多语言配音，Seed Audio 1.0 是其中的音频能力之一。 | Integration |
| [参考音频质量与高声线限制](#case-8) | Seed Audio 1.0 案例 | 基于实际使用评估日语稳定性、情绪跟随、参考音频精度，以及高声线机械感风险。 | Evaluation |
| [社交故事旁白内容引擎](#case-9) | Seed Audio 1.0 案例 | 把公开文字故事帖转成音频优先娱乐内容，并评估它能否成为可重复的内容引擎。 | Demo |
| [图像引导的角色声音探索](#case-10) | Seed Audio 1.0 案例 | 用参考图片做早期角色声音 casting，同时把 pitch 和 tone 稳定性视为未解决的生产风险。 | Evaluation |
| [低成本测试声音表演与拟音](#case-11) | Seed Audio 1.0 案例 | 在投入下游视频生成前，把 Seed-Audio 作为声音表演和拟音的低成本测试层。 | Evaluation |
| [用 Claude 在 Premiere 中编排音乐与音效](#case-12) | Seed Audio 1.0 案例 | 将音乐、音效和人声拆成独立生成，再让 Claude 把音频装配进 Premiere，同时保留对节奏与淡入淡出的手动控制。 | Tutorial |
| [参考音频格斗解说时序测试](#case-13) | Seed Audio 1.0 案例 | 先把 Seedance 成片作为 Seed Audio 的参考输入，再根据画面动作生成带时间轴的解说词，并把时序对齐当作主要评估风险。 | Evaluation |
| [用克隆旁白驱动动态图形技能工作流](#case-14) | Seed Audio 1.0 案例 | 先用 Seed Audio 克隆自己的声音，再把生成的旁白当作时间轴骨架，驱动带文本、图形动画、BGM 和字幕的动态图形视频。 | Tutorial |
| [Agent 重写正向版本的视频旁白测试](#case-15) | Seed Audio 1.0 案例 | 把现有视频交给 agent，让它为新的情绪方向重写脚本，再用 Seed Audio 合成匹配的新旁白，然后重建画面。 | Evaluation |
| [单照片 Scenario MCP 冒险预告片](#case-16) | Seed Audio 1.0 案例 | 用一张人像加一条编排 prompt，就能让 Codex/GPT 的 MCP 工作流在一次运行里完成多场景 Seedance 镜头、Seed Audio 旁白、配乐和成片包装。 | Integration |
| [按节拍对齐的预告片声音设计](#case-17) | Seed Audio 1.0 案例 | 先锁定角色和静帧，再把预告片剪辑对齐到音乐时间点，并只在需要精确落点的旁白或强调音效位置使用 Seed Audio。 | Tutorial |
| [用 Seed Audio 完成的双图动画短片](#case-18) | Seed Audio 1.0 案例 | 把一张或两张参考图当作视觉锁定层，再让 Seed Audio 负责配乐，最后由 Seedance 把短片扩展成完整动画。 | Demo |
| [同画面换音频的 TTS 质量对比](#case-19) | Seed Audio 1.0 案例 | 在锁定正式 TTS 方案前，先保持成片画面不变，只替换音轨，就能更快比较 Seed Audio 与其他 TTS 的情绪、口音和原声泄漏问题。 | Evaluation |
| [音效棚的音频优先表演参考](#case-20) | Seed Audio 1.0 案例 | 把房间音、环境声、角色行为和对白当成一个 Seed Audio 场景一次生成，再把完成音频和角色图片一起作为后续视频模型的表演参考。 | Tutorial |
| [阿拉伯语对话支持限制测试](#case-21) | Seed Audio 1.0 案例 | 在把 Seed Audio 用进未支持语言流程前，先做一次短的阿拉伯语对白或 voiceover 测试，因为当前版本即使在支持语言可用，到了未支持语言也可能直接失败。 | Limit |

| 章节 | 用途 |
|---|---|
| [快速开始](#quick-start) | 试用一段台词，或提交 API 请求。 |
| [相关仓库](#related-repositories) | 查看 EvoLink MCP 的项目仓库。 |
| [致谢](#acknowledge) | 查看署名并报告需要纠正的问题。 |

## 🔊 场景音频工作流
<a id="scene-audio"></a>

<a id="seed-audio-1-5-case-1"></a>
<a id="case-22"></a>
### 案例 22: [在 ComfyUI 生成第一段音频](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (作者 [@byteplus-sa](https://github.com/byteplus-sa))

**将 Seed Audio 1.5 节点连到音频预览，先生成一句台词。**

BytePlus 文档展示了文本生成音频的步骤，也说明了参考输入、视频翻译和分轨如何切换。

![文本生成音频模式下的 Seed Audio 1.5 节点](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/byteplus-first-clip.png)

类型: Integration | 日期: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
<a id="case-23"></a>
### 案例 23: [在 Pippit 设计海岸环境声](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (作者 [@Pippit](https://www.pippit.ai/))

**在同一条提示词里分清海浪、风声和配乐的主次。**

Pippit 提供可播放的海岸示例和提示词，让海浪在前景，配乐保持克制。

[![播放海岸场景](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/coast.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/coast.mp4)

**Pippit 公开提示词:**

```
Waves break against the rocks. Wind rises, then softens. Keep the sea in front of a restrained musical backdrop.
```

*此日期为查阅日期，来源未标发布日期。*

类型: Demo | 日期: 2026-11-28

---

<a id="seed-audio-1-5-case-3"></a>
<a id="case-24"></a>
### 案例 24: [试听场景配音与时间轴广告](https://popcraft.ai/models/seed-audio-1-5) (作者 [@Popcraft](https://popcraft.ai/))

**分别试听配音片段和广告，关注人声、音效和音乐各在什么时间进入。**

Popcraft 展示了两段成品。配音视频在画面上标明各声音层，广告则展示多个声音如何按时间推进。

[![播放配音示例](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/video.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/video.mp4)

[![播放带时间轴的广告](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/audio.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/audio.mp3)

*此日期为查阅日期，来源未标发布日期。*

类型: Demo | 日期: 2026-11-28

---


## 🗂 Seed Audio 1.0 案例
<a id="seed-audio-1-0"></a>

[查看 Seed Audio 1.0 的全部 21 个案例](docs/seed-audio-1.0/README_zh-CN.md)

<a id="case-1"></a>
### 案例 1: [用六人音频引导 Seedance 视频](https://x.com/gokayfem/status/2070429287950188547) (作者 [@gokayfem](https://x.com/gokayfem))

**构建音频优先的视频工作流：先用公开 Seed Audio prompt 生成六个角色对白和背景音效，再进入图像与 Seedance 视频生成。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-1)

类型: Tutorial | 日期: 2026-06-26

---

<a id="case-2"></a>
### 案例 2: [多片段故事视频的音频规划](https://x.com/gavinpurcell/status/2070246132341727506) (作者 [@gavinpurcell](https://x.com/gavinpurcell))

**评估多片段故事视频中的 agentic soundscape 生成，并保留音效与画面动作仍可能不匹配的限制。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-2)

类型: Evaluation | 日期: 2026-06-25

---

<a id="case-3"></a>
### 案例 3: [音频优先的 Seedance 参考工作流](https://x.com/EvoLinkAi/status/2070722722217578562) (作者 [@EvoLinkAi](https://x.com/EvoLinkAi))

**采用官方三步流程：先生成 Seed-Audio，再创建关键视觉图，最后把音频和视觉一起作为 Seedance 2 reference-to-video 的参考。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-3)

类型: Tutorial | 日期: 2026-06-27

---

<a id="case-4"></a>
### 案例 4: [带环境声的两分钟对白](https://x.com/tarumainfo/status/2071255504907891186) (作者 [@tarumainfo](https://x.com/tarumainfo))

**用脚本格式编写音频剧 prompt，同时指定环境声、角色声音、背景音乐和逐句表演方向。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-4)

类型: Tutorial | 日期: 2026-06-28

---

<a id="case-5"></a>
### 案例 5: [博物馆导览式场景对白](https://x.com/TomLikesRobots/status/2070923534449119424) (作者 [@TomLikesRobots](https://x.com/TomLikesRobots))

**测试场景级对白推理：Seed-Audio 能从紧凑情境 prompt 中生成台词、表达方式和角色声音。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-5)

类型: Demo | 日期: 2026-06-27

---

<a id="case-6"></a>
### 案例 6: [参考声音 MC 工作流](https://x.com/JPAI_HEAVEN/status/2070842306329227264) (作者 [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN))

**从参考素材生成固定 MC 声音，将音频切分后作为 Seedance 2.0 lip-sync 视频参考。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-6)

类型: Tutorial | 日期: 2026-06-27

---

<a id="case-7"></a>
### 案例 7: [Claude MCP 旁白与多语言配音集成](https://x.com/higgsfield/status/2070916672106680360) (作者 [@higgsfield](https://x.com/higgsfield))

**通过 Higgsfield MCP 在 Claude 内完成旁白、声音克隆和多语言配音，Seed Audio 1.0 是其中的音频能力之一。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-7)

类型: Integration | 日期: 2026-06-27

---

<a id="case-8"></a>
### 案例 8: [参考音频质量与高声线限制](https://x.com/genel_ai/status/2070438167019409582) (作者 [@genel_ai](https://x.com/genel_ai))

**基于实际使用评估日语稳定性、情绪跟随、参考音频精度，以及高声线机械感风险。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-8)

类型: Evaluation | 日期: 2026-06-26

---

<a id="case-9"></a>
### 案例 9: [社交故事旁白内容引擎](https://twitter.com/deepwhitman/status/2071485165390704837) (作者 [@deepwhitman](https://x.com/deepwhitman))

**把公开文字故事帖转成音频优先娱乐内容，并评估它能否成为可重复的内容引擎。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-9)

类型: Demo | 日期: 2026-06-29

---

<a id="case-10"></a>
### 案例 10: [图像引导的角色声音探索](https://x.com/tc50501/status/2070498347824337389) (作者 [@tc50501](https://x.com/tc50501))

**用参考图片做早期角色声音 casting，同时把 pitch 和 tone 稳定性视为未解决的生产风险。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-10)

类型: Evaluation | 日期: 2026-06-26

---

<a id="case-11"></a>
### 案例 11: [低成本测试声音表演与拟音](https://x.com/TomLikesRobots/status/2070288519684108353) (作者 [@TomLikesRobots](https://x.com/TomLikesRobots))

**在投入下游视频生成前，把 Seed-Audio 作为声音表演和拟音的低成本测试层。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-11)

类型: Evaluation | 日期: 2026-06-25

---

<a id="case-12"></a>
### 案例 12: [用 Claude 在 Premiere 中编排音乐与音效](https://x.com/mattworkman/status/2076148989687181705) (作者 [@mattworkman](https://x.com/mattworkman))

**将音乐、音效和人声拆成独立生成，再让 Claude 把音频装配进 Premiere，同时保留对节奏与淡入淡出的手动控制。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-12)

类型: Tutorial | 日期: 2026-07-12

---

<a id="case-13"></a>
### 案例 13: [参考音频格斗解说时序测试](https://x.com/aimikoda/status/2076526254417735781) (作者 [@aimikoda](https://x.com/aimikoda))

**先把 Seedance 成片作为 Seed Audio 的参考输入，再根据画面动作生成带时间轴的解说词，并把时序对齐当作主要评估风险。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-13)

类型: Evaluation | 日期: 2026-07-13

---

<a id="case-14"></a>
### 案例 14: [用克隆旁白驱动动态图形技能工作流](https://x.com/akiyoshisan/status/2077650497536987154) (作者 [@akiyoshisan](https://x.com/akiyoshisan))

**先用 Seed Audio 克隆自己的声音，再把生成的旁白当作时间轴骨架，驱动带文本、图形动画、BGM 和字幕的动态图形视频。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-14)

类型: Tutorial | 日期: 2026-07-16

---

<a id="case-15"></a>
### 案例 15: [Agent 重写正向版本的视频旁白测试](https://x.com/fabianstelzer/status/2077138756939727067) (作者 [@fabianstelzer](https://x.com/fabianstelzer))

**把现有视频交给 agent，让它为新的情绪方向重写脚本，再用 Seed Audio 合成匹配的新旁白，然后重建画面。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-15)

类型: Evaluation | 日期: 2026-07-14

---

<a id="case-16"></a>
### 案例 16: [单照片 Scenario MCP 冒险预告片](https://x.com/emmanuel_2m/status/2078227114818707891) (作者 [@emmanuel_2m](https://x.com/emmanuel_2m))

**用一张人像加一条编排 prompt，就能让 Codex/GPT 的 MCP 工作流在一次运行里完成多场景 Seedance 镜头、Seed Audio 旁白、配乐和成片包装。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-16)

类型: Integration | 日期: 2026-07-17

---

<a id="case-17"></a>
### 案例 17: [按节拍对齐的预告片声音设计](https://x.com/maxescu/status/2078146037517312129) (作者 [@maxescu](https://x.com/maxescu))

**先锁定角色和静帧，再把预告片剪辑对齐到音乐时间点，并只在需要精确落点的旁白或强调音效位置使用 Seed Audio。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-17)

类型: Tutorial | 日期: 2026-07-17

---

<a id="case-18"></a>
### 案例 18: [用 Seed Audio 完成的双图动画短片](https://x.com/Dani__oros/status/2077829108818657420) (作者 [@Dani__oros](https://x.com/Dani__oros))

**把一张或两张参考图当作视觉锁定层，再让 Seed Audio 负责配乐，最后由 Seedance 把短片扩展成完整动画。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-18)

类型: Demo | 日期: 2026-07-16

---

<a id="case-19"></a>
### 案例 19: [同画面换音频的 TTS 质量对比](https://x.com/takareinhard/status/2079028004202918291) (作者 [@takareinhard](https://x.com/takareinhard))

**在锁定正式 TTS 方案前，先保持成片画面不变，只替换音轨，就能更快比较 Seed Audio 与其他 TTS 的情绪、口音和原声泄漏问题。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-19)

类型: Evaluation | 日期: 2026-07-20

---

<a id="case-20"></a>
### 案例 20: [音效棚的音频优先表演参考](https://x.com/WriterMcG/status/2079351581460287890) (作者 [@WriterMcG](https://x.com/WriterMcG))

**把房间音、环境声、角色行为和对白当成一个 Seed Audio 场景一次生成，再把完成音频和角色图片一起作为后续视频模型的表演参考。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-20)

类型: Tutorial | 日期: 2026-07-20

---

<a id="case-21"></a>
### 案例 21: [阿拉伯语对话支持限制测试](https://x.com/tawleefai/status/2079626302835884345) (作者 [@tawleefai](https://x.com/tawleefai))

**在把 Seed Audio 用进未支持语言流程前，先做一次短的阿拉伯语对白或 voiceover 测试，因为当前版本即使在支持语言可用，到了未支持语言也可能直接失败。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-CN.md#case-21)

类型: Limit | 日期: 2026-07-21

---

<a id="related-repositories"></a>
## 相关仓库

[EvoLink MCP Plugin](https://github.com/Evolink-AI/mcp-plugin)

<a id="acknowledge"></a>
## 🙏 致谢

[@gokayfem](https://x.com/gokayfem), [@gavinpurcell](https://x.com/gavinpurcell), [@EvoLinkAi](https://x.com/EvoLinkAi), [@tarumainfo](https://x.com/tarumainfo), [@TomLikesRobots](https://x.com/TomLikesRobots), [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN), [@higgsfield](https://x.com/higgsfield), [@genel_ai](https://x.com/genel_ai), [@deepwhitman](https://x.com/deepwhitman), [@tc50501](https://x.com/tc50501), [@mattworkman](https://x.com/mattworkman), [@aimikoda](https://x.com/aimikoda), [@akiyoshisan](https://x.com/akiyoshisan), [@fabianstelzer](https://x.com/fabianstelzer), [@emmanuel_2m](https://x.com/emmanuel_2m), [@maxescu](https://x.com/maxescu), [@Dani__oros](https://x.com/Dani__oros), [@takareinhard](https://x.com/takareinhard), [@WriterMcG](https://x.com/WriterMcG), [@tawleefai](https://x.com/tawleefai), [@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

*若发现断链、署名错误或素材权利问题，请提交至 [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.5-Guide-and-Usecases/issues/new/choose).*
