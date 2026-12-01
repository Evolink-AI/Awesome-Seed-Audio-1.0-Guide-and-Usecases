<div align="center">

<a href="https://evolink.ai/seed-audio-1-5?utm_source=github&amp;utm_medium=banner&amp;utm_campaign=awesome-seed-audio-1-5-usecases&amp;utm_content=readme_banner"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/cover-5x2-33c002fa9521889d.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![在 Playground 試用](https://img.shields.io/badge/%E5%9C%A8%20Playground%20%E8%A9%A6%E7%94%A8-3e64ff)](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=badge&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=model_try#playground)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 使用指南與案例

> **如何實際使用**
>
> 1. 開啟 EvoLink Playground，依手上的素材選擇工作流程。
> 2. 第一次生成語音時，貼上快速開始中的短句，生成後試聽。
> 3. 使用 API 或 MCP 時，依下方 EvoLink 設定及請求範例操作。
>
> [快速開始](#quick-start) · [取得 API 金鑰](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_use_key)

<a id="introduction"></a>
## 🍌 簡介

用 EvoLink 文件和 MCP 準備第一個任務。下方示範如何把一句台詞寫成聲音腳本，以及何時改用翻譯配音或音訊分軌。

<a id="overview"></a>
## 📊 概覽

Seed Audio 1.5 能在同一場景中安排對白、環境聲、音效和配樂。按照素材與所需成品選擇模式。

| 模式 | 輸入 | 輸出 |
|---|---|---|
| [文字轉音訊](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_scene) | 附完整台詞的劇本，可選一張參考圖或經授權的聲音參考 | 一條場景混音 |
| [影片配聲](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-to-audio?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_to_audio) | 一支影片及新對白與音效的指示 | 對齊畫面的聲軌，可選含新聲軌的影片和字幕 |
| [翻譯配音](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-dubbing?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_dubbing) | 含中文或英文對白的影片與目標語言，可用詞彙表或核准的目標語 SRT 控制用詞 | 配音影片，可選字幕 |
| [音訊分軌](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-audio-separation?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_separation) | 一條混音及所需聲軌的描述 | 獨立的對白、音效和音樂軌 |

**3 個 Seed Audio 1.5 精選案例.** 每個案例附原始來源、作者、操作重點、證據類型及日期。

> [!NOTE]
> 案例涵蓋可搭建的工作流程和可試聽的公開成品。

[如何撰寫提示詞](#how-to-write-prompts) · [查看 EvoLink 的 Seed Audio 1.5 介紹](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=landing_overview)

<a id="quick-start"></a>
## ⚡ 快速開始

先在 EvoLink Playground 試一段短旁白。下方 API 範例示範如何將現有混音拆成多條音軌。

[在 Playground 試用](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_playground#playground) · [取得 API 金鑰](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=api_key)

**可以先複製這段提示詞:**

```
A warm English-speaking narrator says: "The rain has finally stopped." Read only that line, slowly and clearly, with no music.
```

音軌分離 API 範例。設定 `EVOLINK_API_KEY`，並把範例網址換成可公開下載的 WAV 或 MP3 HTTPS 網址。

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

將回傳的任務 `id` 填入 `TASK_ID`。查詢直到任務完成，再開啟 `results` 內的音檔網址。

```bash
TASK_ID='paste-task-id-here'
curl --fail-with-body "https://api.evolink.ai/v1/tasks/$TASK_ID" \
  -H "Authorization: Bearer $EVOLINK_API_KEY"
```

[開啟 EvoLink 文件](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_docs) · [連接 EvoLink MCP](https://evolink.ai/mcp?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_mcp) · [閱讀 EvoLink 第一次操作教學](https://evolink.ai/blog/how-to-use-seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_task_guide)

<a id="how-to-write-prompts"></a>
## ✍️ 如何撰寫提示詞

依場景需要選擇控制精度。三個例句使用同一個錄音室場景。

**1. 簡短描述**

單人說話時，交代說話人、台詞和最重要的聲音限制。

```
A calm English-speaking host says: "The studio is ready." Speak at a relaxed pace over quiet room tone. No music.
```

**2. 聲音腳本**

多人時，指定對話順序、音色、語速和各層聲音的主次。

```
Setting: a quiet recording studio.
Host, low and steady: "The studio is ready."
Guest, brighter and slightly quicker: "Let’s do one more take."
A chair scrapes between the lines. Keep the dialogue clear over the room tone.
```

**3. 時間軸聲音腳本**

需要對齊畫面時，以 [開始:結束] 標註聲音與淡入淡出，再對照影片檢查。

```
[0.0:5.0] Quiet indoor room tone.
[0.3:0.7] A short latch click near the listener.
[1.0:2.8] A calm host says in English: "The studio is ready."
[2.0:5.0] Soft piano enters below the voice and fades out at the end. Read only the quoted dialogue.
```

**寫清楚哪些聲音資訊**

- 角色聲音。寫清語言、聲線、年齡感、情緒與語速，並將每段參考聲音對應到角色。
- 台詞與非語言人聲。只把需要說出的話放進引號，將呼吸、輕笑和停頓寫成獨立指示。
- 環境和音效。描述場景、聲源、距離、強弱與變化的觸發點。
- 配樂。選擇樂器和氛圍，寫明進出時間，混音時維持對白清晰。
- 分軌。寫清需要幾軌，並描述各軌應包含的聲音。

[查看分軌提示詞指南](https://evolink.ai/blog/seed-audio-1-5-audio-separation-prompts?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=prompt_separation_guide)

[簡介](#introduction) · [概覽](#overview) · [如何撰寫提示詞](#how-to-write-prompts) · [場景音訊工作流程](#scene-audio) · [Seed Audio 1.0 案例](#seed-audio-1-0)

## 📑 目錄

| 案例 | 分類 | 展示重點 | 類型 |
|---|---|---|---|
| [在 ComfyUI 生成第一段音訊](#case-22) | 場景音訊工作流程 | 將 Seed Audio 1.5 節點接到音訊預覽，先生成一句台詞。 | Integration |
| [在 Pippit 設計海岸環境音](#case-23) | 場景音訊工作流程 | 在同一段提示詞中安排海浪、風聲和音樂的主次。 | Demo |
| [試聽場景配音和時間軸廣告](#case-24) | 場景音訊工作流程 | 比較配音和廣告，聽清人聲、音效和音樂的進場時機。 | Demo |
| [用六人音訊引導 Seedance 影片](#case-1) | Seed Audio 1.0 案例 | 建立音訊優先的影片工作流，讓多人對白和背景音效引導後續影片生成。 | Tutorial |
| [多片段故事影片的音訊規劃](#case-2) | Seed Audio 1.0 案例 | 測試 Seed-Audio 1.0 是否能減少多片段故事影片中的節奏和一致性問題。 | Evaluation |
| [音訊優先的 Seedance 參考工作流](#case-3) | Seed Audio 1.0 案例 | 組織三步工作流：先生成音訊，再建立關鍵視覺圖，最後把兩者作為 Seedance 參考。 | Tutorial |
| [帶環境聲的兩分鐘對白](#case-4) | Seed Audio 1.0 案例 | 評估 Seed-Audio 1.0 在多聲音、環境聲和背景音樂並存的短音訊劇場景中的表現。 | Tutorial |
| [博物館導覽式場景對白](#case-5) | Seed Audio 1.0 案例 | 測試場景級語言推理能力：由 Seed-Audio 生成對白、語氣和不同角色聲音。 | Demo |
| [參考聲音 MC 工作流](#case-6) | Seed Audio 1.0 案例 | 在進入後續影片生成前，評估適用於固定 MC 或系列旁白的參考聲音工作流。 | Tutorial |
| [Claude MCP 旁白與多語配音整合](#case-7) | Seed Audio 1.0 案例 | 評估 Seed-Audio 1.0 在面向助手的創意工作區中，承擔旁白、聲音克隆和多語配音的價值。 | Integration |
| [參考音訊品質與高聲線限制](#case-8) | Seed Audio 1.0 案例 | 評估日語語音、情緒跟隨、參考音訊精度，以及高聲線可能出現機械感的風險。 | Evaluation |
| [社群故事旁白內容引擎](#case-9) | Seed Audio 1.0 案例 | 測試把文字貼文轉成音訊優先娛樂內容的社群故事旁白格式。 | Demo |
| [圖像引導的角色聲音探索](#case-10) | Seed Audio 1.0 案例 | 把參考圖生成音訊用於早期角色聲音探索，而不是最終鎖定角色聲音。 | Evaluation |
| [低成本測試聲音表演與擬音](#case-11) | Seed Audio 1.0 案例 | 在投入影片生成前，把 Seed-Audio 1.0 作為聲音表演和擬音的低成本迭代層來評估。 | Evaluation |
| [用 Claude 在 Premiere 中編排音樂與音效](#case-12) | Seed Audio 1.0 案例 | 將音樂、音效和人聲拆成獨立生成，再讓 Claude 把音訊組裝進 Premiere，同時保留對節奏與淡入淡出的手動控制。 | Tutorial |
| [參考音訊格鬥解說時序測試](#case-13) | Seed Audio 1.0 案例 | 先把 Seedance 成片當作 Seed Audio 的參考輸入，再依照畫面動作生成帶時間軸的解說詞，並把時序對齊視為主要評估風險。 | Evaluation |
| [用複製旁白驅動動態圖形技能工作流](#case-14) | Seed Audio 1.0 案例 | 先用 Seed Audio 複製自己的聲音，再把生成的旁白當作時間軸骨架，驅動帶文字、圖形動畫、BGM 和字幕的動態圖形影片。 | Tutorial |
| [Agent 重寫正向版本的影片旁白測試](#case-15) | Seed Audio 1.0 案例 | 把現有影片交給 agent，讓它為新的情緒方向重寫腳本，再用 Seed Audio 合成匹配的新旁白，最後重建畫面。 | Evaluation |
| [單照片 Scenario MCP 冒險預告片](#case-16) | Seed Audio 1.0 案例 | 用一張人像加一條總控 prompt，就能讓 Codex/GPT 的 MCP 工作流在一次執行裡完成多場景 Seedance 鏡頭、Seed Audio 旁白、配樂與成片包裝。 | Integration |
| [按節拍對齊的預告片聲音設計](#case-17) | Seed Audio 1.0 案例 | 先鎖定角色與靜幀，再把預告片剪輯對齊到音樂時間點，並只在需要精準落點的旁白或強調音效位置使用 Seed Audio。 | Tutorial |
| [用 Seed Audio 完成的雙圖動畫短片](#case-18) | Seed Audio 1.0 案例 | 把一張或兩張參考圖當作視覺鎖定層，再讓 Seed Audio 負責配樂，最後由 Seedance 把短片擴展成完整動畫。 | Demo |
| [同畫面換音訊的 TTS 品質對比](#case-19) | Seed Audio 1.0 案例 | 在鎖定正式 TTS 方案前，先保持成片畫面不變，只替換音軌，就能更快比較 Seed Audio 與其他 TTS 的情緒、口音和原聲洩漏問題。 | Evaluation |
| [音效棚的音訊優先表演參考](#case-20) | Seed Audio 1.0 案例 | 把房間音、環境聲、角色行為和對白當成一個 Seed Audio 場景一次生成，再把完成音訊和角色圖片一起作為後續影片模型的表演參考。 | Tutorial |
| [阿拉伯語對話支援限制測試](#case-21) | Seed Audio 1.0 案例 | 在把 Seed Audio 用進未支援語言流程前，先做一次短的阿拉伯語對白或 voiceover 測試，因為目前版本即使在支援語言可用，到了未支援語言也可能直接失敗。 | Limit |

| 章節 | 用途 |
|---|---|
| [快速開始](#quick-start) | 試用一段台詞，或送出 API 請求。 |
| [相關儲存庫](#related-repositories) | 查看 EvoLink MCP 專案。 |
| [致謝](#acknowledge) | 查看署名並回報需要更正的問題。 |

## 🔊 場景音訊工作流程
<a id="scene-audio"></a>

<a id="seed-audio-1-5-case-1"></a>
<a id="case-22"></a>
### 案例 22: [在 ComfyUI 生成第一段音訊](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (作者 [@byteplus-sa](https://github.com/byteplus-sa))

**將 Seed Audio 1.5 節點接到音訊預覽，先生成一句台詞。**

BytePlus 示範如何以文字生成音訊，也說明參考輸入、影片翻譯和分軌的切換方式。

![文字生成音訊模式下的 Seed Audio 1.5 節點](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/byteplus-first-clip.png)

類型: Integration | 日期: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
<a id="case-23"></a>
### 案例 23: [在 Pippit 設計海岸環境音](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (作者 [@Pippit](https://www.pippit.ai/))

**在同一段提示詞中安排海浪、風聲和音樂的主次。**

Pippit 提供可播放的海岸範例及提示詞，將海浪留在前景，讓配樂輕輕襯托。

[![播放海岸場景](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/coast.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/coast.mp4)

**Pippit 公開提示詞:**

```
Waves break against the rocks. Wind rises, then softens. Keep the sea in front of a restrained musical backdrop.
```

*此日期為查閱日期，來源未標註發布日期。*

類型: Demo | 日期: 2026-11-28

---

<a id="seed-audio-1-5-case-3"></a>
<a id="case-24"></a>
### 案例 24: [試聽場景配音和時間軸廣告](https://popcraft.ai/models/seed-audio-1-5) (作者 [@Popcraft](https://popcraft.ai/))

**比較配音和廣告，聽清人聲、音效和音樂的進場時機。**

Popcraft 展示兩段成品。配音影片標註聲音層，廣告呈現多個聲音依時間推進的效果。

[![播放配音範例](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/video.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/video.mp4)

[![播放時間軸廣告](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/audio.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/audio.mp3)

*此日期為查閱日期，來源未標註發布日期。*

類型: Demo | 日期: 2026-11-28

---


## 🗂 Seed Audio 1.0 案例
<a id="seed-audio-1-0"></a>

[查看 Seed Audio 1.0 的全部 21 個案例](docs/seed-audio-1.0/README_zh-TW.md)

<a id="case-1"></a>
### 案例 1: [用六人音訊引導 Seedance 影片](https://x.com/gokayfem/status/2070429287950188547) (作者 [@gokayfem](https://x.com/gokayfem))

**建立音訊優先的影片工作流，讓多人對白和背景音效引導後續影片生成。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-1)

類型: Tutorial | 日期: 2026-06-26

---

<a id="case-2"></a>
### 案例 2: [多片段故事影片的音訊規劃](https://x.com/gavinpurcell/status/2070246132341727506) (作者 [@gavinpurcell](https://x.com/gavinpurcell))

**測試 Seed-Audio 1.0 是否能減少多片段故事影片中的節奏和一致性問題。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-2)

類型: Evaluation | 日期: 2026-06-25

---

<a id="case-3"></a>
### 案例 3: [音訊優先的 Seedance 參考工作流](https://x.com/EvoLinkAi/status/2070722722217578562) (作者 [@EvoLinkAi](https://x.com/EvoLinkAi))

**組織三步工作流：先生成音訊，再建立關鍵視覺圖，最後把兩者作為 Seedance 參考。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-3)

類型: Tutorial | 日期: 2026-06-27

---

<a id="case-4"></a>
### 案例 4: [帶環境聲的兩分鐘對白](https://x.com/tarumainfo/status/2071255504907891186) (作者 [@tarumainfo](https://x.com/tarumainfo))

**評估 Seed-Audio 1.0 在多聲音、環境聲和背景音樂並存的短音訊劇場景中的表現。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-4)

類型: Tutorial | 日期: 2026-06-28

---

<a id="case-5"></a>
### 案例 5: [博物館導覽式場景對白](https://x.com/TomLikesRobots/status/2070923534449119424) (作者 [@TomLikesRobots](https://x.com/TomLikesRobots))

**測試場景級語言推理能力：由 Seed-Audio 生成對白、語氣和不同角色聲音。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-5)

類型: Demo | 日期: 2026-06-27

---

<a id="case-6"></a>
### 案例 6: [參考聲音 MC 工作流](https://x.com/JPAI_HEAVEN/status/2070842306329227264) (作者 [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN))

**在進入後續影片生成前，評估適用於固定 MC 或系列旁白的參考聲音工作流。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-6)

類型: Tutorial | 日期: 2026-06-27

---

<a id="case-7"></a>
### 案例 7: [Claude MCP 旁白與多語配音整合](https://x.com/higgsfield/status/2070916672106680360) (作者 [@higgsfield](https://x.com/higgsfield))

**評估 Seed-Audio 1.0 在面向助手的創意工作區中，承擔旁白、聲音克隆和多語配音的價值。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-7)

類型: Integration | 日期: 2026-06-27

---

<a id="case-8"></a>
### 案例 8: [參考音訊品質與高聲線限制](https://x.com/genel_ai/status/2070438167019409582) (作者 [@genel_ai](https://x.com/genel_ai))

**評估日語語音、情緒跟隨、參考音訊精度，以及高聲線可能出現機械感的風險。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-8)

類型: Evaluation | 日期: 2026-06-26

---

<a id="case-9"></a>
### 案例 9: [社群故事旁白內容引擎](https://twitter.com/deepwhitman/status/2071485165390704837) (作者 [@deepwhitman](https://x.com/deepwhitman))

**測試把文字貼文轉成音訊優先娛樂內容的社群故事旁白格式。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-9)

類型: Demo | 日期: 2026-06-29

---

<a id="case-10"></a>
### 案例 10: [圖像引導的角色聲音探索](https://x.com/tc50501/status/2070498347824337389) (作者 [@tc50501](https://x.com/tc50501))

**把參考圖生成音訊用於早期角色聲音探索，而不是最終鎖定角色聲音。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-10)

類型: Evaluation | 日期: 2026-06-26

---

<a id="case-11"></a>
### 案例 11: [低成本測試聲音表演與擬音](https://x.com/TomLikesRobots/status/2070288519684108353) (作者 [@TomLikesRobots](https://x.com/TomLikesRobots))

**在投入影片生成前，把 Seed-Audio 1.0 作為聲音表演和擬音的低成本迭代層來評估。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-11)

類型: Evaluation | 日期: 2026-06-25

---

<a id="case-12"></a>
### 案例 12: [用 Claude 在 Premiere 中編排音樂與音效](https://x.com/mattworkman/status/2076148989687181705) (作者 [@mattworkman](https://x.com/mattworkman))

**將音樂、音效和人聲拆成獨立生成，再讓 Claude 把音訊組裝進 Premiere，同時保留對節奏與淡入淡出的手動控制。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-12)

類型: Tutorial | 日期: 2026-07-12

---

<a id="case-13"></a>
### 案例 13: [參考音訊格鬥解說時序測試](https://x.com/aimikoda/status/2076526254417735781) (作者 [@aimikoda](https://x.com/aimikoda))

**先把 Seedance 成片當作 Seed Audio 的參考輸入，再依照畫面動作生成帶時間軸的解說詞，並把時序對齊視為主要評估風險。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-13)

類型: Evaluation | 日期: 2026-07-13

---

<a id="case-14"></a>
### 案例 14: [用複製旁白驅動動態圖形技能工作流](https://x.com/akiyoshisan/status/2077650497536987154) (作者 [@akiyoshisan](https://x.com/akiyoshisan))

**先用 Seed Audio 複製自己的聲音，再把生成的旁白當作時間軸骨架，驅動帶文字、圖形動畫、BGM 和字幕的動態圖形影片。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-14)

類型: Tutorial | 日期: 2026-07-16

---

<a id="case-15"></a>
### 案例 15: [Agent 重寫正向版本的影片旁白測試](https://x.com/fabianstelzer/status/2077138756939727067) (作者 [@fabianstelzer](https://x.com/fabianstelzer))

**把現有影片交給 agent，讓它為新的情緒方向重寫腳本，再用 Seed Audio 合成匹配的新旁白，最後重建畫面。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-15)

類型: Evaluation | 日期: 2026-07-14

---

<a id="case-16"></a>
### 案例 16: [單照片 Scenario MCP 冒險預告片](https://x.com/emmanuel_2m/status/2078227114818707891) (作者 [@emmanuel_2m](https://x.com/emmanuel_2m))

**用一張人像加一條總控 prompt，就能讓 Codex/GPT 的 MCP 工作流在一次執行裡完成多場景 Seedance 鏡頭、Seed Audio 旁白、配樂與成片包裝。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-16)

類型: Integration | 日期: 2026-07-17

---

<a id="case-17"></a>
### 案例 17: [按節拍對齊的預告片聲音設計](https://x.com/maxescu/status/2078146037517312129) (作者 [@maxescu](https://x.com/maxescu))

**先鎖定角色與靜幀，再把預告片剪輯對齊到音樂時間點，並只在需要精準落點的旁白或強調音效位置使用 Seed Audio。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-17)

類型: Tutorial | 日期: 2026-07-17

---

<a id="case-18"></a>
### 案例 18: [用 Seed Audio 完成的雙圖動畫短片](https://x.com/Dani__oros/status/2077829108818657420) (作者 [@Dani__oros](https://x.com/Dani__oros))

**把一張或兩張參考圖當作視覺鎖定層，再讓 Seed Audio 負責配樂，最後由 Seedance 把短片擴展成完整動畫。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-18)

類型: Demo | 日期: 2026-07-16

---

<a id="case-19"></a>
### 案例 19: [同畫面換音訊的 TTS 品質對比](https://x.com/takareinhard/status/2079028004202918291) (作者 [@takareinhard](https://x.com/takareinhard))

**在鎖定正式 TTS 方案前，先保持成片畫面不變，只替換音軌，就能更快比較 Seed Audio 與其他 TTS 的情緒、口音和原聲洩漏問題。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-19)

類型: Evaluation | 日期: 2026-07-20

---

<a id="case-20"></a>
### 案例 20: [音效棚的音訊優先表演參考](https://x.com/WriterMcG/status/2079351581460287890) (作者 [@WriterMcG](https://x.com/WriterMcG))

**把房間音、環境聲、角色行為和對白當成一個 Seed Audio 場景一次生成，再把完成音訊和角色圖片一起作為後續影片模型的表演參考。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-20)

類型: Tutorial | 日期: 2026-07-20

---

<a id="case-21"></a>
### 案例 21: [阿拉伯語對話支援限制測試](https://x.com/tawleefai/status/2079626302835884345) (作者 [@tawleefai](https://x.com/tawleefai))

**在把 Seed Audio 用進未支援語言流程前，先做一次短的阿拉伯語對白或 voiceover 測試，因為目前版本即使在支援語言可用，到了未支援語言也可能直接失敗。**

[Seed Audio 1.0 案例](docs/seed-audio-1.0/README_zh-TW.md#case-21)

類型: Limit | 日期: 2026-07-21

---

<a id="related-repositories"></a>
## 相關儲存庫

[EvoLink MCP Plugin](https://github.com/Evolink-AI/mcp-plugin)

<a id="acknowledge"></a>
## 🙏 致謝

[@gokayfem](https://x.com/gokayfem), [@gavinpurcell](https://x.com/gavinpurcell), [@EvoLinkAi](https://x.com/EvoLinkAi), [@tarumainfo](https://x.com/tarumainfo), [@TomLikesRobots](https://x.com/TomLikesRobots), [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN), [@higgsfield](https://x.com/higgsfield), [@genel_ai](https://x.com/genel_ai), [@deepwhitman](https://x.com/deepwhitman), [@tc50501](https://x.com/tc50501), [@mattworkman](https://x.com/mattworkman), [@aimikoda](https://x.com/aimikoda), [@akiyoshisan](https://x.com/akiyoshisan), [@fabianstelzer](https://x.com/fabianstelzer), [@emmanuel_2m](https://x.com/emmanuel_2m), [@maxescu](https://x.com/maxescu), [@Dani__oros](https://x.com/Dani__oros), [@takareinhard](https://x.com/takareinhard), [@WriterMcG](https://x.com/WriterMcG), [@tawleefai](https://x.com/tawleefai), [@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

*若發現連結失效、署名有誤或權利問題，請回報至 [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.5-Guide-and-Usecases/issues/new/choose).*
