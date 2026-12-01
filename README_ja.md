<div align="center">

<a href="https://evolink.ai/seed-audio-1-5?utm_source=github&amp;utm_medium=banner&amp;utm_campaign=awesome-seed-audio-1-5-usecases&amp;utm_content=readme_banner"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/cover-5x2-33c002fa9521889d.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![Playgroundで試す](https://img.shields.io/badge/Playground%E3%81%A7%E8%A9%A6%E3%81%99-3e64ff)](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=badge&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=model_try#playground)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 使い方と事例

> **Seed Audio 1.5 の使い方**
>
> 1. EvoLink Playgroundを開き、素材に合うワークフローを選びます。
> 2. 初めて音声を生成するときは、クイックスタートの短いセリフを貼り付け、生成結果を聴きます。
> 3. APIやMCPを使う場合は、以下のEvoLinkの設定手順とリクエスト例に従います。
>
> [クイックスタート](#quick-start) · [APIキーを取得](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_use_key)

<a id="introduction"></a>
## 🍌 はじめに

EvoLink のドキュメントと MCP から最初のタスクを準備します。一言のセリフから音声台本を書く方法と、吹き替えや音声分離に切り替える目安を紹介します。

<a id="overview"></a>
## 📊 概要

Seed Audio 1.5 ではセリフ、環境音、効果音、音楽を一つのシーンにまとめられます。手元の素材と必要な出力に合わせてモードを選びます。

| ワークフロー | 入力 | 出力 |
|---|---|---|
| [テキストからシーン音声を生成](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_scene) | 正確なセリフを含む台本。必要に応じて画像 1 枚か、使用許諾のある声の参照素材 | シーンの音声ミックス |
| [動画から音声を生成](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-to-audio?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_to_audio) | 動画と新しいセリフや効果音の台本 | 映像に同期した音声。動画と字幕の出力は任意 |
| [動画の吹き替え](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-dubbing?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_dubbing) | 中国語または英語のセリフがある動画と翻訳先言語。用語集または承認済みの翻訳先 SRT で文言を指定 | 吹き替え動画。字幕は任意 |
| [音声の分離](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-audio-separation?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_separation) | ミックス音声と抽出したいトラックの説明 | セリフ、効果音、音楽の個別トラック |

**3 件の Seed Audio 1.5 事例.** 各ケースに出典、作者、試し方、根拠の種類と日付を記載しています。

> [!NOTE]
> 実行手順が公開された連携事例と、音を確認できる作例を掲載しています。

[プロンプトの書き方](#how-to-write-prompts) · [EvoLink の Seed Audio 1.5 概要を見る](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=landing_overview)

<a id="quick-start"></a>
## ⚡ クイックスタート

EvoLink Playgroundで短いナレーションを試します。下のAPI例では、既存のミックスをトラックに分離します。

[Playgroundで試す](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_playground#playground) · [APIキーを取得](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=api_key)

**最初に試すプロンプト:**

```
A warm English-speaking narrator says: "The rain has finally stopped." Read only that line, slowly and clearly, with no music.
```

APIでトラックを分離する例です。`EVOLINK_API_KEY` を設定し、サンプルURLを自分のWAVまたはMP3の公開HTTPS URLに置き換えます。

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

レスポンスのタスク `id` を `TASK_ID` に設定します。タスクが完了するまで状態を確認し、`results` の音声URLを開きます。

```bash
TASK_ID='paste-task-id-here'
curl --fail-with-body "https://api.evolink.ai/v1/tasks/$TASK_ID" \
  -H "Authorization: Bearer $EVOLINK_API_KEY"
```

[EvoLink のドキュメントを開く](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_docs) · [EvoLink MCP を接続する](https://evolink.ai/mcp?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_mcp) · [EvoLink の初回チュートリアルを読む](https://evolink.ai/blog/how-to-use-seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_task_guide)

<a id="how-to-write-prompts"></a>
## ✍️ プロンプトの書き方

必要な制御の細かさで書き方を選びます。三つの例は同じ録音スタジオを題材にしています。

**1. 短い描写**

一人の声なら、話者、発話内容、必要な音を指定します。

```
A calm English-speaking host says: "The studio is ready." Speak at a relaxed pace over quiet room tone. No music.
```

**2. 音声台本**

会話の順序、声質、話す速さ、背後に残す音を決めます。

```
Setting: a quiet recording studio.
Host, low and steady: "The studio is ready."
Guest, brighter and slightly quicker: "Let’s do one more take."
A chair scrapes between the lines. Keep the dialogue clear over the room tone.
```

**3. タイムコード付き台本**

音やフェードを [開始:終了] で指定し、映像と合わせて確認します。

```
[0.0:5.0] Quiet indoor room tone.
[0.3:0.7] A short latch click near the listener.
[1.0:2.8] A calm host says in English: "The studio is ready."
[2.0:5.0] Soft piano enters below the voice and fades out at the end. Read only the quoted dialogue.
```

**指定する要素**

- 声と話し方。言語、年齢感、声質、感情、話す速さを指定し、参照音声を役に割り当てます。
- セリフと発声。読み上げる言葉だけを引用符で囲み、呼吸、笑い、間は別に指示します。
- 環境音と効果音。場所、音源、距離、強弱、変化のきっかけを書きます。
- 音楽。楽器と雰囲気、入りと終わりを指定し、音量はセリフより下げます。
- 音声分離。必要なトラック数と、各トラックに含める音を指定します。

[音声分離のプロンプトガイドを読む](https://evolink.ai/blog/seed-audio-1-5-audio-separation-prompts?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=prompt_separation_guide)

[はじめに](#introduction) · [概要](#overview) · [プロンプトの書き方](#how-to-write-prompts) · [シーン音声のワークフロー](#scene-audio) · [Seed Audio 1.0 の事例](#seed-audio-1-0)

## 📑 目次

| ケース | カテゴリ | 確認できること | タイプ |
|---|---|---|---|
| [ComfyUI で最初の音声を生成する](#case-22) | シーン音声のワークフロー | ノードを試聴用の出力に接続し、まず一言のセリフを生成します。 | Integration |
| [Pippit で海岸の音を演出する](#case-23) | シーン音声のワークフロー | 一つの指示で波、風、音楽の優先順位を決めます。 | Demo |
| [吹き替えとタイムコード付き広告を試聴する](#case-24) | シーン音声のワークフロー | セリフ、効果音、音楽がどのタイミングで入るかを聞き比べます。 | Demo |
| [6 人の音声で Seedance 動画を誘導](#case-1) | Seed Audio 1.0 の事例 | マルチスピーカーの対話と背景効果が後のビデオ生成をガイドする、オーディオファーストのビデオワークフローを構築します。 | Tutorial |
| [マルチクリップ物語動画の音声設計](#case-2) | Seed Audio 1.0 の事例 | Seed-Audio 1.0 がマルチクリップ ビデオ ストーリーのタイミングと一貫性の問題を軽減できるかどうかをテストします。 | Evaluation |
| [音声先行の Seedance 参照ワークフロー](#case-3) | Seed Audio 1.0 の事例 | 音声の生成、キービジュアルの作成、両方を Seedance リファレンスとして使用するという 3 ステップのワークフローを構築します。 | Tutorial |
| [環境音付き 2 分間ダイアログ](#case-4) | Seed Audio 1.0 の事例 | 複数の音声、アンビエンス、BGM を備えたコンパクトなオーディオ ドラマ シーン用の Seed-Audio 1.0 を評価します。 | Tutorial |
| [博物館ガイド風の場面対話](#case-5) | Seed Audio 1.0 の事例 | Seed-Audio が対話、伝達、および明確なキャラクターの声を生成するシーンレベルの言語推論をテストします。 | Demo |
| [参照音声 MC ワークフロー](#case-6) | Seed Audio 1.0 の事例 | ダウンストリームビデオ生成前に、反復的な MC またはシリーズのナレーションのリファレンス音声ワークフローを評価します。 | Tutorial |
| [Claude MCP のボイスオーバーと多言語吹き替え統合](#case-7) | Seed Audio 1.0 の事例 | ナレーション、音声クローン、およびダビングのためのアシスタントネイティブのクリエイティブワークスペースの一部として Seed-Audio 1.0 を評価します。 | Integration |
| [参照音声品質と高音ボイスの制約](#case-8) | Seed Audio 1.0 の事例 | 日本語の音声、感情の追従性、基準音声の精度、高音の合成音のリスクを評価します。 | Evaluation |
| [SNS ストーリー朗読エンジン](#case-9) | Seed Audio 1.0 の事例 | テキスト投稿がオーディオファーストのエンターテイメントになるソーシャルストーリーのナレーション形式をテストします。 | Demo |
| [画像参照によるキャラクター音声探索](#case-10) | Seed Audio 1.0 の事例 | 最終的なボイスロック制作ではなく、初期のキャラクターボイスキャストとして参照イメージオーディオを評価します。 | Evaluation |
| [声の演技とフォーリーの低コスト検証](#case-11) | Seed Audio 1.0 の事例 | ビデオ生成に取り組む前に、音声演技とフォーリー用の低コストの反復レイヤーとして Seed-Audio 1.0 を評価します。 | Evaluation |
| [Claude で音楽と効果音を Premiere に組み込む](#case-12) | Seed Audio 1.0 の事例 | 音楽、効果音、音声を別々に生成し、Claude に Premiere 上で組み立てさせながら、タイミングとフェードを手動で調整できる状態を保ちます。 | Tutorial |
| [参照音声による格闘実況タイミング検証](#case-13) | Seed Audio 1.0 の事例 | 完成した Seedance 編集を Seed Audio の参照入力にし、映像アクションから時間指定の実況文を作り、タイミング一致を主な評価リスクとして扱います。 | Evaluation |
| [クローン音声で動かすモーショングラフィックス技能フロー](#case-14) | Seed Audio 1.0 の事例 | Seed Audio で自分の声をクローン化し、そのナレーションを時間軸の骨格として、テキスト、図形アニメーション、BGM、字幕を含むモーショングラフィックス動画を組み立てます。 | Tutorial |
| [エージェントが前向き版へ書き換える音声テスト](#case-15) | Seed Audio 1.0 の事例 | 既存の動画を agent に渡し、新しいトーン向けに script を書き換えさせてから、Seed Audio で合う voiceover を生成し、映像を組み直します。 | Evaluation |
| [1枚写真の Scenario MCP 冒険トレーラー](#case-16) | Seed Audio 1.0 の事例 | 1枚の人物写真と1本の総合指示だけで、Codex/GPT の MCP 連携に複数の Seedance 映像、Seed Audio のナレーション、音楽、仕上げ処理まで一括で進めさせます。 | Integration |
| [ビート同期の予告編サウンド設計](#case-17) | Seed Audio 1.0 の事例 | 先に登場人物と静止画を固め、その後で予告編のカットを音楽の時間軸に合わせ、正確な入りが必要なナレーションや強調効果音だけに Seed Audio を使います。 | Tutorial |
| [Seed Audio を使う2枚画像アニメ短編](#case-18) | Seed Audio 1.0 の事例 | 1〜2 枚の参照画像を見た目の固定軸にし、Seed Audio に音楽を任せ、Seedance で短編を完成したアニメ映像へ広げます。 | Demo |
| [同一映像で音声だけ差し替える TTS 品質比較](#case-19) | Seed Audio 1.0 の事例 | 本番の TTS スタックを決める前に、完成クリップの映像を固定したまま音声だけ差し替え、Seed Audio と他の TTS の感情表現、訛り、元音声の残り方を比べます。 | Evaluation |
| [サウンドステージ音声先行の演技リファレンス](#case-20) | Seed Audio 1.0 の事例 | 部屋の音、環境音、キャラクターの振る舞い、台詞を Seed Audio 上で一つのシーンとしてまとめて作り、その完成音声をキャラクター画像と一緒に動画モデルの演技リファレンスとして再利用します。 | Tutorial |
| [アラビア語対話サポートの制限テスト](#case-21) | Seed Audio 1.0 の事例 | 非対応言語パイプラインで Seed Audio を前提にする前に、短いアラビア語の台詞や voiceover テストを走らせてください。現行版は対応言語では使えても、非対応言語では破綻する可能性があります。 | Limit |

| セクション | 目的 |
|---|---|
| [クイックスタート](#quick-start) | 短いセリフを試すか、APIリクエストを送ります。 |
| [関連リポジトリ](#related-repositories) | EvoLink MCP のリポジトリを確認します。 |
| [謝辞](#acknowledge) | クレジットを確認し、訂正を依頼します。 |

## 🔊 シーン音声のワークフロー
<a id="scene-audio"></a>

<a id="seed-audio-1-5-case-1"></a>
<a id="case-22"></a>
### ケース 22: [ComfyUI で最初の音声を生成する](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (投稿者 [@byteplus-sa](https://github.com/byteplus-sa))

**ノードを試聴用の出力に接続し、まず一言のセリフを生成します。**

BytePlus はテキストからの生成と、参照入力、動画翻訳、ステム分離への切り替えを説明しています。

![テキスト音声生成モードの Seed Audio 1.5 ノード](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/byteplus-first-clip.png)

タイプ: Integration | 日付: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
<a id="case-23"></a>
### ケース 23: [Pippit で海岸の音を演出する](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (投稿者 [@Pippit](https://www.pippit.ai/))

**一つの指示で波、風、音楽の優先順位を決めます。**

Pippit では、波を前面に出した作例を、対応するプロンプトとともに公開しています。

[![海岸の音を再生](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/coast.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/coast.mp4)

**Pippitの公開プロンプト:**

```
Waves break against the rocks. Wind rises, then softens. Keep the sea in front of a restrained musical backdrop.
```

*確認日。参照元に公開日の記載はありません。*

タイプ: Demo | 日付: 2026-11-28

---

<a id="seed-audio-1-5-case-3"></a>
<a id="case-24"></a>
### ケース 24: [吹き替えとタイムコード付き広告を試聴する](https://popcraft.ai/models/seed-audio-1-5) (投稿者 [@Popcraft](https://popcraft.ai/))

**セリフ、効果音、音楽がどのタイミングで入るかを聞き比べます。**

Popcraft は、音の層を画面に示す吹き替えと、複数の声や効果音を時間順に配した広告を紹介しています。

[![吹き替えの例を再生](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/video.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/video.mp4)

[![タイムコード付き広告の例を再生](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/audio.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/audio.mp3)

*確認日。参照元に公開日の記載はありません。*

タイプ: Demo | 日付: 2026-11-28

---


## 🗂 Seed Audio 1.0 の事例
<a id="seed-audio-1-0"></a>

[Seed Audio 1.0 の全21事例を見る](docs/seed-audio-1.0/README_ja.md)

<a id="case-1"></a>
### ケース 1: [6 人の音声で Seedance 動画を誘導](https://x.com/gokayfem/status/2070429287950188547) (投稿者 [@gokayfem](https://x.com/gokayfem))

**マルチスピーカーの対話と背景効果が後のビデオ生成をガイドする、オーディオファーストのビデオワークフローを構築します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-1)

タイプ: Tutorial | 日付: 2026-06-26

---

<a id="case-2"></a>
### ケース 2: [マルチクリップ物語動画の音声設計](https://x.com/gavinpurcell/status/2070246132341727506) (投稿者 [@gavinpurcell](https://x.com/gavinpurcell))

**Seed-Audio 1.0 がマルチクリップ ビデオ ストーリーのタイミングと一貫性の問題を軽減できるかどうかをテストします。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-2)

タイプ: Evaluation | 日付: 2026-06-25

---

<a id="case-3"></a>
### ケース 3: [音声先行の Seedance 参照ワークフロー](https://x.com/EvoLinkAi/status/2070722722217578562) (投稿者 [@EvoLinkAi](https://x.com/EvoLinkAi))

**音声の生成、キービジュアルの作成、両方を Seedance リファレンスとして使用するという 3 ステップのワークフローを構築します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-3)

タイプ: Tutorial | 日付: 2026-06-27

---

<a id="case-4"></a>
### ケース 4: [環境音付き 2 分間ダイアログ](https://x.com/tarumainfo/status/2071255504907891186) (投稿者 [@tarumainfo](https://x.com/tarumainfo))

**複数の音声、アンビエンス、BGM を備えたコンパクトなオーディオ ドラマ シーン用の Seed-Audio 1.0 を評価します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-4)

タイプ: Tutorial | 日付: 2026-06-28

---

<a id="case-5"></a>
### ケース 5: [博物館ガイド風の場面対話](https://x.com/TomLikesRobots/status/2070923534449119424) (投稿者 [@TomLikesRobots](https://x.com/TomLikesRobots))

**Seed-Audio が対話、伝達、および明確なキャラクターの声を生成するシーンレベルの言語推論をテストします。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-5)

タイプ: Demo | 日付: 2026-06-27

---

<a id="case-6"></a>
### ケース 6: [参照音声 MC ワークフロー](https://x.com/JPAI_HEAVEN/status/2070842306329227264) (投稿者 [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN))

**ダウンストリームビデオ生成前に、反復的な MC またはシリーズのナレーションのリファレンス音声ワークフローを評価します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-6)

タイプ: Tutorial | 日付: 2026-06-27

---

<a id="case-7"></a>
### ケース 7: [Claude MCP のボイスオーバーと多言語吹き替え統合](https://x.com/higgsfield/status/2070916672106680360) (投稿者 [@higgsfield](https://x.com/higgsfield))

**ナレーション、音声クローン、およびダビングのためのアシスタントネイティブのクリエイティブワークスペースの一部として Seed-Audio 1.0 を評価します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-7)

タイプ: Integration | 日付: 2026-06-27

---

<a id="case-8"></a>
### ケース 8: [参照音声品質と高音ボイスの制約](https://x.com/genel_ai/status/2070438167019409582) (投稿者 [@genel_ai](https://x.com/genel_ai))

**日本語の音声、感情の追従性、基準音声の精度、高音の合成音のリスクを評価します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-8)

タイプ: Evaluation | 日付: 2026-06-26

---

<a id="case-9"></a>
### ケース 9: [SNS ストーリー朗読エンジン](https://twitter.com/deepwhitman/status/2071485165390704837) (投稿者 [@deepwhitman](https://x.com/deepwhitman))

**テキスト投稿がオーディオファーストのエンターテイメントになるソーシャルストーリーのナレーション形式をテストします。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-9)

タイプ: Demo | 日付: 2026-06-29

---

<a id="case-10"></a>
### ケース 10: [画像参照によるキャラクター音声探索](https://x.com/tc50501/status/2070498347824337389) (投稿者 [@tc50501](https://x.com/tc50501))

**最終的なボイスロック制作ではなく、初期のキャラクターボイスキャストとして参照イメージオーディオを評価します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-10)

タイプ: Evaluation | 日付: 2026-06-26

---

<a id="case-11"></a>
### ケース 11: [声の演技とフォーリーの低コスト検証](https://x.com/TomLikesRobots/status/2070288519684108353) (投稿者 [@TomLikesRobots](https://x.com/TomLikesRobots))

**ビデオ生成に取り組む前に、音声演技とフォーリー用の低コストの反復レイヤーとして Seed-Audio 1.0 を評価します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-11)

タイプ: Evaluation | 日付: 2026-06-25

---

<a id="case-12"></a>
### ケース 12: [Claude で音楽と効果音を Premiere に組み込む](https://x.com/mattworkman/status/2076148989687181705) (投稿者 [@mattworkman](https://x.com/mattworkman))

**音楽、効果音、音声を別々に生成し、Claude に Premiere 上で組み立てさせながら、タイミングとフェードを手動で調整できる状態を保ちます。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-12)

タイプ: Tutorial | 日付: 2026-07-12

---

<a id="case-13"></a>
### ケース 13: [参照音声による格闘実況タイミング検証](https://x.com/aimikoda/status/2076526254417735781) (投稿者 [@aimikoda](https://x.com/aimikoda))

**完成した Seedance 編集を Seed Audio の参照入力にし、映像アクションから時間指定の実況文を作り、タイミング一致を主な評価リスクとして扱います。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-13)

タイプ: Evaluation | 日付: 2026-07-13

---

<a id="case-14"></a>
### ケース 14: [クローン音声で動かすモーショングラフィックス技能フロー](https://x.com/akiyoshisan/status/2077650497536987154) (投稿者 [@akiyoshisan](https://x.com/akiyoshisan))

**Seed Audio で自分の声をクローン化し、そのナレーションを時間軸の骨格として、テキスト、図形アニメーション、BGM、字幕を含むモーショングラフィックス動画を組み立てます。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-14)

タイプ: Tutorial | 日付: 2026-07-16

---

<a id="case-15"></a>
### ケース 15: [エージェントが前向き版へ書き換える音声テスト](https://x.com/fabianstelzer/status/2077138756939727067) (投稿者 [@fabianstelzer](https://x.com/fabianstelzer))

**既存の動画を agent に渡し、新しいトーン向けに script を書き換えさせてから、Seed Audio で合う voiceover を生成し、映像を組み直します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-15)

タイプ: Evaluation | 日付: 2026-07-14

---

<a id="case-16"></a>
### ケース 16: [1枚写真の Scenario MCP 冒険トレーラー](https://x.com/emmanuel_2m/status/2078227114818707891) (投稿者 [@emmanuel_2m](https://x.com/emmanuel_2m))

**1枚の人物写真と1本の総合指示だけで、Codex/GPT の MCP 連携に複数の Seedance 映像、Seed Audio のナレーション、音楽、仕上げ処理まで一括で進めさせます。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-16)

タイプ: Integration | 日付: 2026-07-17

---

<a id="case-17"></a>
### ケース 17: [ビート同期の予告編サウンド設計](https://x.com/maxescu/status/2078146037517312129) (投稿者 [@maxescu](https://x.com/maxescu))

**先に登場人物と静止画を固め、その後で予告編のカットを音楽の時間軸に合わせ、正確な入りが必要なナレーションや強調効果音だけに Seed Audio を使います。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-17)

タイプ: Tutorial | 日付: 2026-07-17

---

<a id="case-18"></a>
### ケース 18: [Seed Audio を使う2枚画像アニメ短編](https://x.com/Dani__oros/status/2077829108818657420) (投稿者 [@Dani__oros](https://x.com/Dani__oros))

**1〜2 枚の参照画像を見た目の固定軸にし、Seed Audio に音楽を任せ、Seedance で短編を完成したアニメ映像へ広げます。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-18)

タイプ: Demo | 日付: 2026-07-16

---

<a id="case-19"></a>
### ケース 19: [同一映像で音声だけ差し替える TTS 品質比較](https://x.com/takareinhard/status/2079028004202918291) (投稿者 [@takareinhard](https://x.com/takareinhard))

**本番の TTS スタックを決める前に、完成クリップの映像を固定したまま音声だけ差し替え、Seed Audio と他の TTS の感情表現、訛り、元音声の残り方を比べます。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-19)

タイプ: Evaluation | 日付: 2026-07-20

---

<a id="case-20"></a>
### ケース 20: [サウンドステージ音声先行の演技リファレンス](https://x.com/WriterMcG/status/2079351581460287890) (投稿者 [@WriterMcG](https://x.com/WriterMcG))

**部屋の音、環境音、キャラクターの振る舞い、台詞を Seed Audio 上で一つのシーンとしてまとめて作り、その完成音声をキャラクター画像と一緒に動画モデルの演技リファレンスとして再利用します。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-20)

タイプ: Tutorial | 日付: 2026-07-20

---

<a id="case-21"></a>
### ケース 21: [アラビア語対話サポートの制限テスト](https://x.com/tawleefai/status/2079626302835884345) (投稿者 [@tawleefai](https://x.com/tawleefai))

**非対応言語パイプラインで Seed Audio を前提にする前に、短いアラビア語の台詞や voiceover テストを走らせてください。現行版は対応言語では使えても、非対応言語では破綻する可能性があります。**

[Seed Audio 1.0 の事例](docs/seed-audio-1.0/README_ja.md#case-21)

タイプ: Limit | 日付: 2026-07-21

---

<a id="related-repositories"></a>
## 関連リポジトリ

[EvoLink MCP Plugin](https://github.com/Evolink-AI/mcp-plugin)

<a id="acknowledge"></a>
## 🙏 謝辞

[@gokayfem](https://x.com/gokayfem), [@gavinpurcell](https://x.com/gavinpurcell), [@EvoLinkAi](https://x.com/EvoLinkAi), [@tarumainfo](https://x.com/tarumainfo), [@TomLikesRobots](https://x.com/TomLikesRobots), [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN), [@higgsfield](https://x.com/higgsfield), [@genel_ai](https://x.com/genel_ai), [@deepwhitman](https://x.com/deepwhitman), [@tc50501](https://x.com/tc50501), [@mattworkman](https://x.com/mattworkman), [@aimikoda](https://x.com/aimikoda), [@akiyoshisan](https://x.com/akiyoshisan), [@fabianstelzer](https://x.com/fabianstelzer), [@emmanuel_2m](https://x.com/emmanuel_2m), [@maxescu](https://x.com/maxescu), [@Dani__oros](https://x.com/Dani__oros), [@takareinhard](https://x.com/takareinhard), [@WriterMcG](https://x.com/WriterMcG), [@tawleefai](https://x.com/tawleefai), [@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

*リンク切れ、誤ったクレジット、権利に関する連絡先は [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.5-Guide-and-Usecases/issues/new/choose).*
