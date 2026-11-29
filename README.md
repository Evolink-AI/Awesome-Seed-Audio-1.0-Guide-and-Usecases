<div align="center">

<a href="https://evolink.ai/seed-audio-1-5?utm_source=github&amp;utm_medium=banner&amp;utm_campaign=awesome-seed-audio-1-5-usecases&amp;utm_content=readme_banner"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/cover.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Guide and Use Cases

> **How to use Seed Audio 1.5**
>
> 1. Install or update the BytePlus ModelArk node pack in ComfyUI. Follow the node guide to configure your ModelArk account for Singapore.
> 2. Add **BytePlus Seed Audio 1.5**, select **text to audio**, and enter a short line of dialogue. Describe the voice and delivery, then add ambience, effects, or music if the scene needs them.
> 3. Connect **audio** to **Preview Audio** or **Save Audio** and run the workflow. Listen to the result before adding more inputs.

## 🍌 Introduction

Use Seed Audio 1.5 to direct dialogue, atmosphere, effects, and music together. The guide covers first runs, reference inputs, dubbing, and listening to public examples.

## 📊 Overview

- **3 selected Seed Audio 1.5 cases**
- The selection covers first-clip setup, scene direction, dubbing, and timed cues.
- Each case names its source and creator, a practical takeaway, the evidence type, and the relevant date.
- Use the guide to set up a first clip, compare listening examples, and choose a workflow for your source material.

> [!NOTE]
> Sources distinguish runnable integrations from prerecorded showcases. The latter demonstrate an output and its creative direction.

[Read the Seed Audio 1.5 overview on EvoLink](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=landing_overview)

<a id="quick-start"></a>
## ⚡ Quick Start

[Open the BytePlus node guide](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Browse all 21 Seed Audio 1.0 cases](docs/seed-audio-1.0/README.md)

**Copy this starter prompt:**

```
A warm English voice says: "Welcome to creative sound." Speak naturally and clearly, with no background music.
```

- Attach authorized reference audio and call the slots `@audio1`, `@audio2`, and so on. For an image reference, attach one character image and describe how the character should speak.
- For an existing edit, use **video to audio** to create a new soundtrack or **video translation** to dub speech into another language. Use **stem separation** when you need individual tracks from an existing mix.
- For dubbing, choose the target language and request subtitles if needed. For stem separation, supply a mix and name the tracks to extract.

## 📑 Menu

| Case | Category | What it shows | Type |
|---|---|---|---|
| [Generate a first clip in ComfyUI](#case-22) | Scene audio workflows | Connect the Seed Audio 1.5 node to an audio preview and start with one spoken line. | Integration |
| [Direct a coastal soundscape in Pippit](#case-23) | Scene audio workflows | Give the waves, wind, and music distinct priorities in the same brief. | Demo |
| [Review dubbing and timed ad audio](#case-24) | Scene audio workflows | Compare a dubbed scene and a timed ad to hear how voices, effects and music are cued. | Demo |
| [Six-Speaker Audio To Guide Seedance Video](#case-1) | Seed Audio 1.0 archive | build an audio-first video pipeline where a public Seed Audio prompt creates six-character dialogue and background effects before image and Seedance video generation. | Tutorial |
| [Multi-Clip Story Video Audio Planning](#case-2) | Seed Audio 1.0 archive | evaluate agent-assisted soundscape generation for multi-clip story videos, including the remaining mismatch risk between effects and on-screen action. | Evaluation |
| [Audio-First Seedance Reference Workflow](#case-3) | Seed Audio 1.0 archive | use a three-step official workflow: generate Seed-Audio first, create a key visual, then feed both audio and visual references into Seedance 2 reference-to-video. | Tutorial |
| [Two-Minute Dialogue With Ambience](#case-4) | Seed Audio 1.0 archive | write script-format audio drama prompts with ambience, character voices, background music, and line-level performance direction. | Tutorial |
| [Museum Guide Scene-Level Dialogue](#case-5) | Seed Audio 1.0 archive | test scene-level dialogue reasoning where Seed-Audio writes delivery and character voices from a compact situational prompt. | Demo |
| [Reference Voice MC Workflow](#case-6) | Seed Audio 1.0 archive | generate a recurring MC voice from reference material, split the resulting audio, and use it as a Seedance 2.0 lip-sync reference. | Tutorial |
| [Claude MCP Voiceover And Dubbing Integration](#case-7) | Seed Audio 1.0 archive | route voiceovers, voice cloning, and multilingual dubbing through Claude via Higgsfield MCP, with Seed Audio 1.0 as part of the audio stack. | Integration |
| [Reference Audio Quality And High-Voice Caveat](#case-8) | Seed Audio 1.0 archive | evaluate Japanese speech stability, emotion following, reference-audio precision, and high-pitch mechanical artifacts from hands-on use. | Evaluation |
| [Narrated Social Story Engine](#case-9) | Seed Audio 1.0 archive | turn public text-story posts into narrated social entertainment and evaluate whether the format can become a repeatable content engine. | Demo |
| [Image-Guided Character Voice Casting](#case-10) | Seed Audio 1.0 archive | use reference images for early character voice casting while treating pitch and tone stability as unresolved production risks. | Evaluation |
| [Voice Acting, Foley, And Low-Cost Testing](#case-11) | Seed Audio 1.0 archive | use Seed-Audio as a low-cost test layer for voice acting and foley before committing to downstream video generation. | Evaluation |
| [Claude-Directed Music And SFX Assembly In Premiere](#case-12) | Seed Audio 1.0 archive | separate music, sound effects, and voice passes, then let Claude assemble the generated audio in Premiere while preserving manual control over timing and fades. | Tutorial |
| [Reference-Audio Fight Commentary Timing Test](#case-13) | Seed Audio 1.0 archive | use a finished Seedance edit as Seed Audio reference input, draft time-coded commentary from the action, and treat timing alignment as the main evaluation risk. | Evaluation |
| [Voice-Cloned Motion Graphics Skill Workflow](#case-14) | Seed Audio 1.0 archive | clone your own voice in Seed Audio, then use the generated narration as the timing spine for storyboarded motion-graphics videos with text, shape animation, BGM, and subtitles. | Tutorial |
| [Agent-Rewritten Positive Video Voiceover Test](#case-15) | Seed Audio 1.0 archive | give an agent an existing video, let it rewrite the script for a new tone, and use Seed Audio to synthesize a matching replacement voiceover before rebuilding the visuals. | Evaluation |
| [One-Photo Scenario MCP Adventure Trailer](#case-16) | Seed Audio 1.0 archive | use a single portrait plus one orchestration prompt to let a Codex/GPT MCP workflow generate multi-scene Seedance shots, Seed Audio narration, score, and packaging in one run. | Integration |
| [Beat-Synced Trailer Sound Design](#case-17) | Seed Audio 1.0 archive | lock characters and stills first, then map trailer cuts to music timestamps and use Seed Audio where narration or accent sound design needs to land precisely. | Tutorial |
| [Two-Image Animated Short With Seed Audio](#case-18) | Seed Audio 1.0 archive | treat one or two reference images as the visual lock, then let Seed Audio provide the score while Seedance expands the short into a finished animated clip. | Demo |
| [Same-Clip TTS Swap Quality Check](#case-19) | Seed Audio 1.0 archive | swap only the audio on the same finished clip to compare emotion, accent, and clone leakage across Seed Audio and rival TTS models before locking a production voice stack. | Evaluation |
| [Soundstage Audio-First Performance Reference](#case-20) | Seed Audio 1.0 archive | describe room tone, ambient sound, character behavior, and dialogue as one Seed Audio scene, then reuse the finished audio plus character images as performance reference for the downstream video model. | Tutorial |
| [Arabic Dialogue Support Limit Test](#case-21) | Seed Audio 1.0 archive | run a short Arabic dialogue or voiceover check before committing to Seed Audio in unsupported-language pipelines, because the current release can fail even when the setup is otherwise usable for supported languages. | Limit |

| Section | Purpose |
|---|---|
| [Quick Start](#quick-start) | Set up a first generation and try the starter prompt. |
| [Related Repositories](#related-repositories) | Open the maintained BytePlus nodes and their documentation. |
| [Acknowledge](#acknowledge) | Review credits and report corrections. |

## 🔊 Scene audio workflows
<a id="scene-audio"></a>

<a id="seed-audio-1-5-case-1"></a>
<a id="case-22"></a>
### Case 22: [Generate a first clip in ComfyUI](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (by [@byteplus-sa](https://github.com/byteplus-sa))

**Connect the Seed Audio 1.5 node to an audio preview and start with one spoken line.**

The BytePlus integration documents a text-to-audio run and explains how to switch to reference inputs, video translation, or stem separation.

![Seed Audio 1.5 node in text-to-audio mode](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/byteplus-first-clip.png)

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
<a id="case-23"></a>
### Case 23: [Direct a coastal soundscape in Pippit](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (by [@Pippit](https://www.pippit.ai/))

**Give the waves, wind, and music distinct priorities in the same brief.**

Pippit publishes a playable coastal scene and a prompt that keeps waves in the foreground while the score stays restrained.

[![Play the coastal scene](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/coast.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/coast.mp4)

*Date observed. The source gives no publication date.*

Type: Demo | Date: 2026-11-28

---

<a id="seed-audio-1-5-case-3"></a>
<a id="case-24"></a>
### Case 24: [Review dubbing and timed ad audio](https://popcraft.ai/models/seed-audio-1-5) (by [@Popcraft](https://popcraft.ai/))

**Compare a dubbed scene and a timed ad to hear how voices, effects and music are cued.**

Popcraft hosts two showcase outputs. The dubbed clip labels the sound layers on screen, and the ad illustrates how multiple voices and effects can follow a timeline.

[![Play the dubbing example](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/video.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/video.mp4)

[![Play the timed ad](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/audio.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/audio.mp3)

*Date observed. The source gives no publication date.*

Type: Demo | Date: 2026-11-28

---


## 🗂 Seed Audio 1.0 archive
<a id="seed-audio-1-0"></a>

[Browse all 21 Seed Audio 1.0 cases](docs/seed-audio-1.0/README.md)

<a id="case-1"></a>
### Case 1: [Six-Speaker Audio To Guide Seedance Video](https://x.com/gokayfem/status/2070429287950188547) (by [@gokayfem](https://x.com/gokayfem))

**build an audio-first video pipeline where a public Seed Audio prompt creates six-character dialogue and background effects before image and Seedance video generation.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-1)

Type: Tutorial | Date: 2026-06-26

---

<a id="case-2"></a>
### Case 2: [Multi-Clip Story Video Audio Planning](https://x.com/gavinpurcell/status/2070246132341727506) (by [@gavinpurcell](https://x.com/gavinpurcell))

**evaluate agent-assisted soundscape generation for multi-clip story videos, including the remaining mismatch risk between effects and on-screen action.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-2)

Type: Evaluation | Date: 2026-06-25

---

<a id="case-3"></a>
### Case 3: [Audio-First Seedance Reference Workflow](https://x.com/EvoLinkAi/status/2070722722217578562) (by [@EvoLinkAi](https://x.com/EvoLinkAi))

**use a three-step official workflow: generate Seed-Audio first, create a key visual, then feed both audio and visual references into Seedance 2 reference-to-video.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-3)

Type: Tutorial | Date: 2026-06-27

---

<a id="case-4"></a>
### Case 4: [Two-Minute Dialogue With Ambience](https://x.com/tarumainfo/status/2071255504907891186) (by [@tarumainfo](https://x.com/tarumainfo))

**write script-format audio drama prompts with ambience, character voices, background music, and line-level performance direction.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-4)

Type: Tutorial | Date: 2026-06-28

---

<a id="case-5"></a>
### Case 5: [Museum Guide Scene-Level Dialogue](https://x.com/TomLikesRobots/status/2070923534449119424) (by [@TomLikesRobots](https://x.com/TomLikesRobots))

**test scene-level dialogue reasoning where Seed-Audio writes delivery and character voices from a compact situational prompt.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-5)

Type: Demo | Date: 2026-06-27

---

<a id="case-6"></a>
### Case 6: [Reference Voice MC Workflow](https://x.com/JPAI_HEAVEN/status/2070842306329227264) (by [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN))

**generate a recurring MC voice from reference material, split the resulting audio, and use it as a Seedance 2.0 lip-sync reference.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-6)

Type: Tutorial | Date: 2026-06-27

---

<a id="case-7"></a>
### Case 7: [Claude MCP Voiceover And Dubbing Integration](https://x.com/higgsfield/status/2070916672106680360) (by [@higgsfield](https://x.com/higgsfield))

**route voiceovers, voice cloning, and multilingual dubbing through Claude via Higgsfield MCP, with Seed Audio 1.0 as part of the audio stack.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-7)

Type: Integration | Date: 2026-06-27

---

<a id="case-8"></a>
### Case 8: [Reference Audio Quality And High-Voice Caveat](https://x.com/genel_ai/status/2070438167019409582) (by [@genel_ai](https://x.com/genel_ai))

**evaluate Japanese speech stability, emotion following, reference-audio precision, and high-pitch mechanical artifacts from hands-on use.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-8)

Type: Evaluation | Date: 2026-06-26

---

<a id="case-9"></a>
### Case 9: [Narrated Social Story Engine](https://twitter.com/deepwhitman/status/2071485165390704837) (by [@deepwhitman](https://x.com/deepwhitman))

**turn public text-story posts into narrated social entertainment and evaluate whether the format can become a repeatable content engine.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-9)

Type: Demo | Date: 2026-06-29

---

<a id="case-10"></a>
### Case 10: [Image-Guided Character Voice Casting](https://x.com/tc50501/status/2070498347824337389) (by [@tc50501](https://x.com/tc50501))

**use reference images for early character voice casting while treating pitch and tone stability as unresolved production risks.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-10)

Type: Evaluation | Date: 2026-06-26

---

<a id="case-11"></a>
### Case 11: [Voice Acting, Foley, And Low-Cost Testing](https://x.com/TomLikesRobots/status/2070288519684108353) (by [@TomLikesRobots](https://x.com/TomLikesRobots))

**use Seed-Audio as a low-cost test layer for voice acting and foley before committing to downstream video generation.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-11)

Type: Evaluation | Date: 2026-06-25

---

<a id="case-12"></a>
### Case 12: [Claude-Directed Music And SFX Assembly In Premiere](https://x.com/mattworkman/status/2076148989687181705) (by [@mattworkman](https://x.com/mattworkman))

**separate music, sound effects, and voice passes, then let Claude assemble the generated audio in Premiere while preserving manual control over timing and fades.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-12)

Type: Tutorial | Date: 2026-07-12

---

<a id="case-13"></a>
### Case 13: [Reference-Audio Fight Commentary Timing Test](https://x.com/aimikoda/status/2076526254417735781) (by [@aimikoda](https://x.com/aimikoda))

**use a finished Seedance edit as Seed Audio reference input, draft time-coded commentary from the action, and treat timing alignment as the main evaluation risk.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-13)

Type: Evaluation | Date: 2026-07-13

---

<a id="case-14"></a>
### Case 14: [Voice-Cloned Motion Graphics Skill Workflow](https://x.com/akiyoshisan/status/2077650497536987154) (by [@akiyoshisan](https://x.com/akiyoshisan))

**clone your own voice in Seed Audio, then use the generated narration as the timing spine for storyboarded motion-graphics videos with text, shape animation, BGM, and subtitles.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-14)

Type: Tutorial | Date: 2026-07-16

---

<a id="case-15"></a>
### Case 15: [Agent-Rewritten Positive Video Voiceover Test](https://x.com/fabianstelzer/status/2077138756939727067) (by [@fabianstelzer](https://x.com/fabianstelzer))

**give an agent an existing video, let it rewrite the script for a new tone, and use Seed Audio to synthesize a matching replacement voiceover before rebuilding the visuals.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-15)

Type: Evaluation | Date: 2026-07-14

---

<a id="case-16"></a>
### Case 16: [One-Photo Scenario MCP Adventure Trailer](https://x.com/emmanuel_2m/status/2078227114818707891) (by [@emmanuel_2m](https://x.com/emmanuel_2m))

**use a single portrait plus one orchestration prompt to let a Codex/GPT MCP workflow generate multi-scene Seedance shots, Seed Audio narration, score, and packaging in one run.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-16)

Type: Integration | Date: 2026-07-17

---

<a id="case-17"></a>
### Case 17: [Beat-Synced Trailer Sound Design](https://x.com/maxescu/status/2078146037517312129) (by [@maxescu](https://x.com/maxescu))

**lock characters and stills first, then map trailer cuts to music timestamps and use Seed Audio where narration or accent sound design needs to land precisely.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-17)

Type: Tutorial | Date: 2026-07-17

---

<a id="case-18"></a>
### Case 18: [Two-Image Animated Short With Seed Audio](https://x.com/Dani__oros/status/2077829108818657420) (by [@Dani__oros](https://x.com/Dani__oros))

**treat one or two reference images as the visual lock, then let Seed Audio provide the score while Seedance expands the short into a finished animated clip.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-18)

Type: Demo | Date: 2026-07-16

---

<a id="case-19"></a>
### Case 19: [Same-Clip TTS Swap Quality Check](https://x.com/takareinhard/status/2079028004202918291) (by [@takareinhard](https://x.com/takareinhard))

**swap only the audio on the same finished clip to compare emotion, accent, and clone leakage across Seed Audio and rival TTS models before locking a production voice stack.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-19)

Type: Evaluation | Date: 2026-07-20

---

<a id="case-20"></a>
### Case 20: [Soundstage Audio-First Performance Reference](https://x.com/WriterMcG/status/2079351581460287890) (by [@WriterMcG](https://x.com/WriterMcG))

**describe room tone, ambient sound, character behavior, and dialogue as one Seed Audio scene, then reuse the finished audio plus character images as performance reference for the downstream video model.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-20)

Type: Tutorial | Date: 2026-07-20

---

<a id="case-21"></a>
### Case 21: [Arabic Dialogue Support Limit Test](https://x.com/tawleefai/status/2079626302835884345) (by [@tawleefai](https://x.com/tawleefai))

**run a short Arabic dialogue or voiceover check before committing to Seed Audio in unsupported-language pipelines, because the current release can fail even when the setup is otherwise usable for supported languages.**

[Read the full archived case](docs/seed-audio-1.0/README.md#case-21)

Type: Limit | Date: 2026-07-21

---

<a id="related-repositories"></a>
## Related Repositories

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 Acknowledge

[@gokayfem](https://x.com/gokayfem), [@gavinpurcell](https://x.com/gavinpurcell), [@EvoLinkAi](https://x.com/EvoLinkAi), [@tarumainfo](https://x.com/tarumainfo), [@TomLikesRobots](https://x.com/TomLikesRobots), [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN), [@higgsfield](https://x.com/higgsfield), [@genel_ai](https://x.com/genel_ai), [@deepwhitman](https://x.com/deepwhitman), [@tc50501](https://x.com/tc50501), [@mattworkman](https://x.com/mattworkman), [@aimikoda](https://x.com/aimikoda), [@akiyoshisan](https://x.com/akiyoshisan), [@fabianstelzer](https://x.com/fabianstelzer), [@emmanuel_2m](https://x.com/emmanuel_2m), [@maxescu](https://x.com/maxescu), [@Dani__oros](https://x.com/Dani__oros), [@takareinhard](https://x.com/takareinhard), [@WriterMcG](https://x.com/WriterMcG), [@tawleefai](https://x.com/tawleefai), [@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

*Report broken links, incorrect attribution, or rights concerns through [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).*
