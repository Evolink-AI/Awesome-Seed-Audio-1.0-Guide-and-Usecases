<div align="center">

<a href="https://evolink.ai/seed-audio-1-5?utm_source=github&amp;utm_medium=banner&amp;utm_campaign=awesome-seed-audio-1-5-usecases&amp;utm_content=readme_banner"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/cover-5x2-33c002fa9521889d.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![Testar no Playground](https://img.shields.io/badge/Testar%20no%20Playground-3e64ff)](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=badge&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=model_try#playground)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Guia e casos de uso

> **Como usar o Seed Audio 1.5**
>
> 1. Abra o EvoLink Playground e escolha o fluxo adequado ao seu material.
> 2. Para gerar a primeira voz, cole a frase do Início rápido, gere o áudio e ouça o resultado.
> 3. Para usar a API ou o MCP, siga a configuração da EvoLink e o exemplo de solicitação abaixo.
>
> [Início rápido](#quick-start) · [Obter chave de API](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_use_key)

<a id="introduction"></a>
## 🍌 Introdução

Prepare sua primeira tarefa com a documentação e o MCP da EvoLink. Os exemplos mostram como transformar uma fala em roteiro sonoro e quando escolher dublagem ou separação de faixas.

<a id="overview"></a>
## 📊 Visão geral

O Seed Audio 1.5 reúne diálogo, som ambiente, efeitos e música em uma cena. Escolha o modo de acordo com o material de entrada e a entrega desejada.

| Fluxo | Entrada | Resultado |
|---|---|---|
| [Áudio de cena a partir de texto](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_scene) | Roteiro com falas exatas e, se necessário, uma imagem ou amostras de voz autorizadas | Uma mixagem da cena |
| [Vídeo para áudio](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-to-audio?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_to_audio) | Um vídeo e um roteiro para novas falas e sons | Trilha sincronizada, com vídeo e legendas opcionais |
| [Dublagem de vídeo](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-dubbing?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_dubbing) | Vídeo com diálogo em chinês ou inglês e o idioma de destino. Use um glossário ou um SRT de destino aprovado para controlar o texto | Vídeo dublado e legendas opcionais |
| [Separação de faixas](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-audio-separation?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_separation) | Uma mixagem e a descrição das faixas desejadas | Faixas separadas para diálogo, efeitos e música |

**3 casos selecionados do Seed Audio 1.5.** Cada caso informa fonte, autoria, ação prática, tipo de evidência e data.

> [!NOTE]
> Os casos incluem integrações reproduzíveis e demonstrações gravadas para escuta.

[Como escrever prompts](#how-to-write-prompts) · [Ver a apresentação do Seed Audio 1.5 no EvoLink](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=landing_overview)

<a id="quick-start"></a>
## ⚡ Início rápido

Teste a frase de narração no EvoLink Playground. O exemplo da API separa as faixas de uma mixagem existente.

[Testar no Playground](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_playground#playground) · [Obter chave de API](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=api_key)

**Copie este prompt para começar:**

```
A warm English-speaking narrator says: "The rain has finally stopped." Read only that line, slowly and clearly, with no music.
```

Exemplo de separação pela API. Defina `EVOLINK_API_KEY` e substitua a URL de exemplo por uma URL HTTPS pública do seu arquivo WAV ou MP3.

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

Copie o `id` retornado para `TASK_ID`. Consulte a tarefa até que seja concluída e abra os links de áudio em `results`.

```bash
TASK_ID='paste-task-id-here'
curl --fail-with-body "https://api.evolink.ai/v1/tasks/$TASK_ID" \
  -H "Authorization: Bearer $EVOLINK_API_KEY"
```

[Abrir a documentação da EvoLink](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_docs) · [Conectar o EvoLink MCP](https://evolink.ai/mcp?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_mcp) · [Ler o tutorial inicial da EvoLink](https://evolink.ai/blog/how-to-use-seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_task_guide)

<a id="how-to-write-prompts"></a>
## ✍️ Como escrever prompts

Escolha o nível de controle. Os três exemplos usam o mesmo estúdio de gravação.

**1. Descrição breve**

Para uma voz, indique a pessoa, a fala exata e os sons indispensáveis.

```
A calm English-speaking host says: "The studio is ready." Speak at a relaxed pace over quiet room tone. No music.
```

**2. Roteiro sonoro**

Defina a ordem das falas, o timbre, o ritmo e os sons de fundo.

```
Setting: a quiet recording studio.
Host, low and steady: "The studio is ready."
Guest, brighter and slightly quicker: "Let’s do one more take."
A chair scrapes between the lines. Keep the dialogue clear over the room tone.
```

**3. Roteiro com marcação de tempo**

Marque entradas e transições com [início:fim]. Confira a sincronia com a imagem.

```
[0.0:5.0] Quiet indoor room tone.
[0.3:0.7] A short latch click near the listener.
[1.0:2.8] A calm host says in English: "The studio is ready."
[2.0:5.0] Soft piano enters below the voice and fades out at the end. Read only the quoted dialogue.
```

**O que especificar**

- Vozes. Indique idioma, idade aparente, timbre, emoção e ritmo. Atribua cada referência a um personagem.
- Falas e vocalizações. Ponha entre aspas só o que deve ser falado. Descreva pausas, risos e respiração à parte.
- Ambiente e efeitos. Informe local, fonte, distância, intensidade e como o som muda.
- Música. Escolha instrumento e clima, marque os fades e deixe a música abaixo da voz.
- Separação. Informe o número de faixas e descreva o que deve ficar em cada uma.

[Ler o guia de prompts de separação](https://evolink.ai/blog/seed-audio-1-5-audio-separation-prompts?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=prompt_separation_guide)

[Introdução](#introduction) · [Visão geral](#overview) · [Como escrever prompts](#how-to-write-prompts) · [Fluxos de áudio para cenas](#scene-audio) · [Casos do Seed Audio 1.0](#seed-audio-1-0)

## 📑 Índice

| Caso | Categoria | O que mostra | Tipo |
|---|---|---|---|
| [Gerar um primeiro clipe no ComfyUI](#case-22) | Fluxos de áudio para cenas | Conecte o nó à prévia de áudio e gere uma fala. | Integration |
| [Criar uma paisagem sonora costeira no Pippit](#case-23) | Fluxos de áudio para cenas | Dê prioridades diferentes às ondas, ao vento e à música na mesma instrução. | Demo |
| [Ouvir uma dublagem e um anúncio cronometrado](#case-24) | Fluxos de áudio para cenas | Compare os momentos em que entram as vozes, os efeitos e a música. | Demo |
| [Áudio com seis falantes para guiar vídeo no Seedance](#case-1) | Casos do Seed Audio 1.0 | Crie um fluxo de trabalho de vídeo que prioriza o áudio, onde diálogos com vários alto-falantes e efeitos de fundo orientam a geração posterior de vídeo. | Tutorial |
| [Planejamento de áudio para histórias em múltiplos clipes](#case-2) | Casos do Seed Audio 1.0 | Testar se o Seed-Audio 1.0 pode reduzir problemas de tempo e consistência em histórias de vídeo com vários clipes. | Evaluation |
| [Workflow Seedance guiado primeiro por áudio](#case-3) | Casos do Seed Audio 1.0 | Estruture um fluxo de trabalho de três etapas: gere áudio, crie um visual principal e use ambos como referências Seedance. | Tutorial |
| [Diálogo de dois minutos com ambiência](#case-4) | Casos do Seed Audio 1.0 | Avalie o Seed-Audio 1.0 para cenas compactas de drama de áudio com múltiplas vozes, ambiente e música de fundo. | Tutorial |
| [Diálogo de cena com guia de museu](#case-5) | Casos do Seed Audio 1.0 | Teste o raciocínio de linguagem em nível de cena onde Seed-Audio gera diálogo, entrega e vozes de personagens distintas. | Demo |
| [Workflow de MC com voz de referência](#case-6) | Casos do Seed Audio 1.0 | Avalie fluxos de trabalho de voz de referência para MC recorrentes ou narração em série antes da geração de vídeo posterior. | Tutorial |
| [Integração de narração e dublagem no Claude MCP](#case-7) | Casos do Seed Audio 1.0 | Avalie o Seed-Audio 1.0 como parte de um espaço de trabalho criativo nativo do assistente para narração, clonagem de voz e dublagem. | Integration |
| [Qualidade de áudio de referência e limite em vozes agudas](#case-8) | Casos do Seed Audio 1.0 | Avaliar a fala japonesa, o acompanhamento de emoções, a precisão do áudio de referência e o risco de som sintético de alta frequência. | Evaluation |
| [Motor de narração para histórias sociais](#case-9) | Casos do Seed Audio 1.0 | Teste formatos de narração de histórias sociais onde as postagens de texto se tornam entretenimento com foco no áudio. | Demo |
| [Casting de voz de personagem guiado por imagem](#case-10) | Casos do Seed Audio 1.0 | Avaliar o áudio da imagem de referência como o elenco inicial da voz do personagem, e não como a produção final do bloqueio de voz. | Evaluation |
| [Teste de baixo custo para atuação vocal e foley](#case-11) | Casos do Seed Audio 1.0 | Avalie o Seed-Audio 1.0 como uma camada de iteração de baixo custo para dublagem e foley antes de se comprometer com a geração de vídeo. | Evaluation |
| [Montagem de música e efeitos com Claude no Premiere](#case-12) | Casos do Seed Audio 1.0 | Separe música, efeitos e voz em passagens distintas e deixe o Claude montar o áudio no Premiere, mantendo controle manual de tempo e fades. | Tutorial |
| [Teste de sincronização de comentário de luta com áudio de referência](#case-13) | Casos do Seed Audio 1.0 | Use uma edição final do Seedance como referência no Seed Audio, escreva um comentário cronometrado a partir da ação e trate o alinhamento de tempo como o principal risco de avaliação. | Evaluation |
| [Workflow de motion graphics com narração clonada](#case-14) | Casos do Seed Audio 1.0 | Clone sua própria voz no Seed Audio e use essa narração como espinha de timing para vídeos de motion graphics com texto, animação de formas, BGM e legendas. | Tutorial |
| [Teste de voiceover para versão positiva reescrita por agente](#case-15) | Casos do Seed Audio 1.0 | Entregue a um agente um vídeo existente, deixe-o reescrever o roteiro para um novo tom e use Seed Audio para sintetizar um novo voiceover correspondente antes de reconstruir os visuais. | Evaluation |
| [Trailer de aventura com Scenario MCP e uma foto](#case-16) | Casos do Seed Audio 1.0 | use um único retrato e um só prompt de orquestração para que um workflow MCP no Codex/GPT gere múltiplas cenas em Seedance, narração com Seed Audio, trilha e empacotamento final em uma única execução. | Integration |
| [Design de som de trailer sincronizado ao beat](#case-17) | Casos do Seed Audio 1.0 | trave primeiro personagens e stills, depois alinhe os cortes do trailer aos timestamps da música e use Seed Audio apenas onde a narração ou os acentos sonoros precisem cair com precisão. | Tutorial |
| [Curta animado com duas imagens e Seed Audio](#case-18) | Casos do Seed Audio 1.0 | trate uma ou duas imagens de referência como trava visual, deixe o Seed Audio cuidar da trilha e use o Seedance para expandir o curta até um clip animado finalizado. | Demo |
| [Comparação TTS com o mesmo clipe](#case-19) | Casos do Seed Audio 1.0 | antes de fechar a stack TTS de produção, mantenha o clipe final com o mesmo visual e troque apenas o áudio para comparar emoção, sotaque e vazamento de identidade entre Seed Audio e outros TTS. | Evaluation |
| [Referência de performance audio-first em soundstage](#case-20) | Casos do Seed Audio 1.0 | descreva ambiência, som de sala, comportamento e diálogo como uma única cena no Seed Audio e reutilize o áudio final junto com imagens dos personagens como referência de performance para o modelo de vídeo. | Tutorial |
| [Teste do limite de suporte ao diálogo em árabe](#case-21) | Casos do Seed Audio 1.0 | faça um teste curto de diálogo ou locução em árabe antes de assumir Seed Audio em um pipeline de idioma não suportado, porque a versão atual pode falhar mesmo quando o restante do fluxo funciona em idiomas compatíveis. | Limit |

| Seção | Finalidade |
|---|---|
| [Início rápido](#quick-start) | Teste uma fala ou envie uma solicitação à API. |
| [Repositórios relacionados](#related-repositories) | Confira o repositório do EvoLink MCP. |
| [Agradecimentos](#acknowledge) | Consultar os créditos e enviar correções. |

## 🔊 Fluxos de áudio para cenas
<a id="scene-audio"></a>

<a id="seed-audio-1-5-case-1"></a>
<a id="case-22"></a>
### Caso 22: [Gerar um primeiro clipe no ComfyUI](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (por [@byteplus-sa](https://github.com/byteplus-sa))

**Conecte o nó à prévia de áudio e gere uma fala.**

A BytePlus descreve a geração por texto e como alternar para referências, tradução de vídeo ou separação de faixas.

![Nó Seed Audio 1.5 no modo de texto para áudio](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/byteplus-first-clip.png)

Tipo: Integration | Data: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
<a id="case-23"></a>
### Caso 23: [Criar uma paisagem sonora costeira no Pippit](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (por [@Pippit](https://www.pippit.ai/))

**Dê prioridades diferentes às ondas, ao vento e à música na mesma instrução.**

O Pippit oferece um exemplo para ouvir e um prompt que põe as ondas em primeiro plano.

[![Reproduzir a cena costeira](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/coast.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/coast.mp4)

**Prompt público do Pippit:**

```
Waves break against the rocks. Wind rises, then softens. Keep the sea in front of a restrained musical backdrop.
```

*Data de consulta. A fonte não indica a data de publicação.*

Tipo: Demo | Data: 2026-11-28

---

<a id="seed-audio-1-5-case-3"></a>
<a id="case-24"></a>
### Caso 24: [Ouvir uma dublagem e um anúncio cronometrado](https://popcraft.ai/models/seed-audio-1-5) (por [@Popcraft](https://popcraft.ai/))

**Compare os momentos em que entram as vozes, os efeitos e a música.**

A Popcraft mostra um vídeo com as camadas identificadas e um anúncio com vozes e efeitos distribuídos em uma linha do tempo.

[![Reproduzir a dublagem](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/video.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/video.mp4)

[![Ouvir o anúncio com marcações de tempo](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/audio.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/audio.mp3)

*Data de consulta. A fonte não indica a data de publicação.*

Tipo: Demo | Data: 2026-11-28

---


## 🗂 Casos do Seed Audio 1.0
<a id="seed-audio-1-0"></a>

[Ver os 21 casos do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md)

<a id="case-1"></a>
### Caso 1: [Áudio com seis falantes para guiar vídeo no Seedance](https://x.com/gokayfem/status/2070429287950188547) (por [@gokayfem](https://x.com/gokayfem))

**Crie um fluxo de trabalho de vídeo que prioriza o áudio, onde diálogos com vários alto-falantes e efeitos de fundo orientam a geração posterior de vídeo.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-1)

Tipo: Tutorial | Data: 2026-06-26

---

<a id="case-2"></a>
### Caso 2: [Planejamento de áudio para histórias em múltiplos clipes](https://x.com/gavinpurcell/status/2070246132341727506) (por [@gavinpurcell](https://x.com/gavinpurcell))

**Testar se o Seed-Audio 1.0 pode reduzir problemas de tempo e consistência em histórias de vídeo com vários clipes.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-2)

Tipo: Evaluation | Data: 2026-06-25

---

<a id="case-3"></a>
### Caso 3: [Workflow Seedance guiado primeiro por áudio](https://x.com/EvoLinkAi/status/2070722722217578562) (por [@EvoLinkAi](https://x.com/EvoLinkAi))

**Estruture um fluxo de trabalho de três etapas: gere áudio, crie um visual principal e use ambos como referências Seedance.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-3)

Tipo: Tutorial | Data: 2026-06-27

---

<a id="case-4"></a>
### Caso 4: [Diálogo de dois minutos com ambiência](https://x.com/tarumainfo/status/2071255504907891186) (por [@tarumainfo](https://x.com/tarumainfo))

**Avalie o Seed-Audio 1.0 para cenas compactas de drama de áudio com múltiplas vozes, ambiente e música de fundo.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-4)

Tipo: Tutorial | Data: 2026-06-28

---

<a id="case-5"></a>
### Caso 5: [Diálogo de cena com guia de museu](https://x.com/TomLikesRobots/status/2070923534449119424) (por [@TomLikesRobots](https://x.com/TomLikesRobots))

**Teste o raciocínio de linguagem em nível de cena onde Seed-Audio gera diálogo, entrega e vozes de personagens distintas.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-5)

Tipo: Demo | Data: 2026-06-27

---

<a id="case-6"></a>
### Caso 6: [Workflow de MC com voz de referência](https://x.com/JPAI_HEAVEN/status/2070842306329227264) (por [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN))

**Avalie fluxos de trabalho de voz de referência para MC recorrentes ou narração em série antes da geração de vídeo posterior.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-6)

Tipo: Tutorial | Data: 2026-06-27

---

<a id="case-7"></a>
### Caso 7: [Integração de narração e dublagem no Claude MCP](https://x.com/higgsfield/status/2070916672106680360) (por [@higgsfield](https://x.com/higgsfield))

**Avalie o Seed-Audio 1.0 como parte de um espaço de trabalho criativo nativo do assistente para narração, clonagem de voz e dublagem.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-7)

Tipo: Integration | Data: 2026-06-27

---

<a id="case-8"></a>
### Caso 8: [Qualidade de áudio de referência e limite em vozes agudas](https://x.com/genel_ai/status/2070438167019409582) (por [@genel_ai](https://x.com/genel_ai))

**Avaliar a fala japonesa, o acompanhamento de emoções, a precisão do áudio de referência e o risco de som sintético de alta frequência.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-8)

Tipo: Evaluation | Data: 2026-06-26

---

<a id="case-9"></a>
### Caso 9: [Motor de narração para histórias sociais](https://twitter.com/deepwhitman/status/2071485165390704837) (por [@deepwhitman](https://x.com/deepwhitman))

**Teste formatos de narração de histórias sociais onde as postagens de texto se tornam entretenimento com foco no áudio.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-9)

Tipo: Demo | Data: 2026-06-29

---

<a id="case-10"></a>
### Caso 10: [Casting de voz de personagem guiado por imagem](https://x.com/tc50501/status/2070498347824337389) (por [@tc50501](https://x.com/tc50501))

**Avaliar o áudio da imagem de referência como o elenco inicial da voz do personagem, e não como a produção final do bloqueio de voz.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-10)

Tipo: Evaluation | Data: 2026-06-26

---

<a id="case-11"></a>
### Caso 11: [Teste de baixo custo para atuação vocal e foley](https://x.com/TomLikesRobots/status/2070288519684108353) (por [@TomLikesRobots](https://x.com/TomLikesRobots))

**Avalie o Seed-Audio 1.0 como uma camada de iteração de baixo custo para dublagem e foley antes de se comprometer com a geração de vídeo.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-11)

Tipo: Evaluation | Data: 2026-06-25

---

<a id="case-12"></a>
### Caso 12: [Montagem de música e efeitos com Claude no Premiere](https://x.com/mattworkman/status/2076148989687181705) (por [@mattworkman](https://x.com/mattworkman))

**Separe música, efeitos e voz em passagens distintas e deixe o Claude montar o áudio no Premiere, mantendo controle manual de tempo e fades.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-12)

Tipo: Tutorial | Data: 2026-07-12

---

<a id="case-13"></a>
### Caso 13: [Teste de sincronização de comentário de luta com áudio de referência](https://x.com/aimikoda/status/2076526254417735781) (por [@aimikoda](https://x.com/aimikoda))

**Use uma edição final do Seedance como referência no Seed Audio, escreva um comentário cronometrado a partir da ação e trate o alinhamento de tempo como o principal risco de avaliação.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-13)

Tipo: Evaluation | Data: 2026-07-13

---

<a id="case-14"></a>
### Caso 14: [Workflow de motion graphics com narração clonada](https://x.com/akiyoshisan/status/2077650497536987154) (por [@akiyoshisan](https://x.com/akiyoshisan))

**Clone sua própria voz no Seed Audio e use essa narração como espinha de timing para vídeos de motion graphics com texto, animação de formas, BGM e legendas.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-14)

Tipo: Tutorial | Data: 2026-07-16

---

<a id="case-15"></a>
### Caso 15: [Teste de voiceover para versão positiva reescrita por agente](https://x.com/fabianstelzer/status/2077138756939727067) (por [@fabianstelzer](https://x.com/fabianstelzer))

**Entregue a um agente um vídeo existente, deixe-o reescrever o roteiro para um novo tom e use Seed Audio para sintetizar um novo voiceover correspondente antes de reconstruir os visuais.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-15)

Tipo: Evaluation | Data: 2026-07-14

---

<a id="case-16"></a>
### Caso 16: [Trailer de aventura com Scenario MCP e uma foto](https://x.com/emmanuel_2m/status/2078227114818707891) (por [@emmanuel_2m](https://x.com/emmanuel_2m))

**use um único retrato e um só prompt de orquestração para que um workflow MCP no Codex/GPT gere múltiplas cenas em Seedance, narração com Seed Audio, trilha e empacotamento final em uma única execução.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-16)

Tipo: Integration | Data: 2026-07-17

---

<a id="case-17"></a>
### Caso 17: [Design de som de trailer sincronizado ao beat](https://x.com/maxescu/status/2078146037517312129) (por [@maxescu](https://x.com/maxescu))

**trave primeiro personagens e stills, depois alinhe os cortes do trailer aos timestamps da música e use Seed Audio apenas onde a narração ou os acentos sonoros precisem cair com precisão.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-17)

Tipo: Tutorial | Data: 2026-07-17

---

<a id="case-18"></a>
### Caso 18: [Curta animado com duas imagens e Seed Audio](https://x.com/Dani__oros/status/2077829108818657420) (por [@Dani__oros](https://x.com/Dani__oros))

**trate uma ou duas imagens de referência como trava visual, deixe o Seed Audio cuidar da trilha e use o Seedance para expandir o curta até um clip animado finalizado.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-18)

Tipo: Demo | Data: 2026-07-16

---

<a id="case-19"></a>
### Caso 19: [Comparação TTS com o mesmo clipe](https://x.com/takareinhard/status/2079028004202918291) (por [@takareinhard](https://x.com/takareinhard))

**antes de fechar a stack TTS de produção, mantenha o clipe final com o mesmo visual e troque apenas o áudio para comparar emoção, sotaque e vazamento de identidade entre Seed Audio e outros TTS.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-19)

Tipo: Evaluation | Data: 2026-07-20

---

<a id="case-20"></a>
### Caso 20: [Referência de performance audio-first em soundstage](https://x.com/WriterMcG/status/2079351581460287890) (por [@WriterMcG](https://x.com/WriterMcG))

**descreva ambiência, som de sala, comportamento e diálogo como uma única cena no Seed Audio e reutilize o áudio final junto com imagens dos personagens como referência de performance para o modelo de vídeo.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-20)

Tipo: Tutorial | Data: 2026-07-20

---

<a id="case-21"></a>
### Caso 21: [Teste do limite de suporte ao diálogo em árabe](https://x.com/tawleefai/status/2079626302835884345) (por [@tawleefai](https://x.com/tawleefai))

**faça um teste curto de diálogo ou locução em árabe antes de assumir Seed Audio em um pipeline de idioma não suportado, porque a versão atual pode falhar mesmo quando o restante do fluxo funciona em idiomas compatíveis.**

[Caso do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md#case-21)

Tipo: Limit | Data: 2026-07-21

---

<a id="related-repositories"></a>
## Repositórios relacionados

[EvoLink MCP Plugin](https://github.com/Evolink-AI/mcp-plugin)

<a id="acknowledge"></a>
## 🙏 Agradecimentos

[@gokayfem](https://x.com/gokayfem), [@gavinpurcell](https://x.com/gavinpurcell), [@EvoLinkAi](https://x.com/EvoLinkAi), [@tarumainfo](https://x.com/tarumainfo), [@TomLikesRobots](https://x.com/TomLikesRobots), [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN), [@higgsfield](https://x.com/higgsfield), [@genel_ai](https://x.com/genel_ai), [@deepwhitman](https://x.com/deepwhitman), [@tc50501](https://x.com/tc50501), [@mattworkman](https://x.com/mattworkman), [@aimikoda](https://x.com/aimikoda), [@akiyoshisan](https://x.com/akiyoshisan), [@fabianstelzer](https://x.com/fabianstelzer), [@emmanuel_2m](https://x.com/emmanuel_2m), [@maxescu](https://x.com/maxescu), [@Dani__oros](https://x.com/Dani__oros), [@takareinhard](https://x.com/takareinhard), [@WriterMcG](https://x.com/WriterMcG), [@tawleefai](https://x.com/tawleefai), [@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

*Relate links quebrados, créditos incorretos ou questões de direitos em [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.5-Guide-and-Usecases/issues/new/choose).*
