<div align="center">

<a href="https://evolink.ai/seed-audio-1-5?utm_source=github&amp;utm_medium=banner&amp;utm_campaign=awesome-seed-audio-1-5-usecases&amp;utm_content=readme_banner"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/cover-5x2-33c002fa9521889d.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![Probar en Playground](https://img.shields.io/badge/Probar%20en%20Playground-3e64ff)](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=badge&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=model_try#playground)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Guía y casos de uso

> **Cómo usar Seed Audio 1.5**
>
> 1. Abre EvoLink Playground y elige el flujo que corresponda a tu material.
> 2. Para generar tu primera voz, pega la frase de Inicio rápido, genera el audio y escucha el resultado.
> 3. Para usar la API o MCP, sigue la configuración de EvoLink y el ejemplo de solicitud de abajo.
>
> [Inicio rápido](#quick-start) · [Obtener clave API](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_use_key)

<a id="introduction"></a>
## 🍌 Introducción

Prepara tu primera tarea con la documentación y el MCP de EvoLink. Los ejemplos muestran cómo convertir una frase en un guion sonoro y cuándo pasar al doblaje o a la separación de pistas.

<a id="overview"></a>
## 📊 Resumen

Seed Audio 1.5 reúne diálogos, ambiente, efectos y música en una escena. Elige el modo según lo que tengas y quieras obtener.

| Flujo | Entrada | Resultado |
|---|---|---|
| [Audio de escena desde texto](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_scene) | Un guion con las frases exactas y, en su caso, una imagen o voces autorizadas | Una mezcla de escena |
| [Vídeo a audio](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-to-audio?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_to_audio) | Un vídeo y un guion para los diálogos y sonidos nuevos | Una pista sincronizada, con vídeo y subtítulos opcionales |
| [Doblaje de vídeo](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-video-dubbing?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_video_dubbing) | Un vídeo con diálogo en chino o inglés y el idioma de destino. Usa un glosario o un SRT de destino aprobado para fijar el texto | Vídeo doblado y subtítulos opcionales |
| [Separación de pistas](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5-audio-separation?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=overview_separation) | Una mezcla y una descripción de las pistas necesarias | Pistas separadas de diálogo, efectos y música |

**3 casos seleccionados de Seed Audio 1.5.** Cada caso identifica la fuente, la autoría, una acción útil, el tipo de prueba y su fecha.

> [!NOTE]
> La selección distingue las integraciones reproducibles de los ejemplos ya grabados.

[Cómo escribir prompts](#how-to-write-prompts) · [Ver la descripción de Seed Audio 1.5 en EvoLink](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=landing_overview)

<a id="quick-start"></a>
## ⚡ Inicio rápido

Prueba la frase de narración en EvoLink Playground. El ejemplo de la API separa las pistas de una mezcla existente.

[Probar en Playground](https://evolink.ai/seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_playground#playground) · [Obtener clave API](https://evolink.ai/dashboard/keys?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=api_key)

**Copia este prompt para empezar:**

```
A warm English-speaking narrator says: "The rain has finally stopped." Read only that line, slowly and clearly, with no music.
```

Ejemplo de separación por API. Configura `EVOLINK_API_KEY` y sustituye la URL de ejemplo por una URL HTTPS pública de tu archivo WAV o MP3.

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

Copia el `id` de la tarea en `TASK_ID`. Consulta la tarea hasta que termine y abre los enlaces de audio de `results`.

```bash
TASK_ID='paste-task-id-here'
curl --fail-with-body "https://api.evolink.ai/v1/tasks/$TASK_ID" \
  -H "Authorization: Bearer $EVOLINK_API_KEY"
```

[Abrir la documentación de EvoLink](https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5/seed-audio-1.5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_docs) · [Conectar EvoLink MCP](https://evolink.ai/mcp?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=quickstart_mcp) · [Leer el tutorial inicial de EvoLink](https://evolink.ai/blog/how-to-use-seed-audio-1-5?utm_source=github&utm_medium=quickstart&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=first_task_guide)

<a id="how-to-write-prompts"></a>
## ✍️ Cómo escribir prompts

Elige el nivel de control. Los tres ejemplos se sitúan en el mismo estudio de grabación.

**1. Descripción breve**

Para una voz, indica quién habla, qué dice y cuáles son los sonidos imprescindibles.

```
A calm English-speaking host says: "The studio is ready." Speak at a relaxed pace over quiet room tone. No music.
```

**2. Guion sonoro**

Fija los turnos, el timbre, el ritmo y los sonidos de fondo.

```
Setting: a quiet recording studio.
Host, low and steady: "The studio is ready."
Guest, brighter and slightly quicker: "Let’s do one more take."
A chair scrapes between the lines. Keep the dialogue clear over the room tone.
```

**3. Guion con tiempos**

Marca los intervalos [inicio:fin] de las entradas y fundidos. Comprueba la sincronía con la imagen.

```
[0.0:5.0] Quiet indoor room tone.
[0.3:0.7] A short latch click near the listener.
[1.0:2.8] A calm host says in English: "The studio is ready."
[2.0:5.0] Soft piano enters below the voice and fades out at the end. Read only the quoted dialogue.
```

**Qué especificar**

- Voces. Indica idioma, edad aparente, tono, emoción y velocidad. Asigna cada referencia a un personaje.
- Diálogo y gestos vocales. Cita solo lo que deba pronunciarse. Escribe risas, respiraciones y pausas por separado.
- Ambiente y efectos. Identifica el lugar, la fuente, su distancia, intensidad y evolución.
- Música. Elige el ambiente y un instrumento, marca los fundidos y mezcla por debajo de la voz.
- Separación. Indica cuántas pistas necesitas y qué contiene cada una.

[Leer la guía de prompts para separar pistas](https://evolink.ai/blog/seed-audio-1-5-audio-separation-prompts?utm_source=github&utm_medium=readme&utm_campaign=awesome-seed-audio-1-5-usecases&utm_content=prompt_separation_guide)

[Introducción](#introduction) · [Resumen](#overview) · [Cómo escribir prompts](#how-to-write-prompts) · [Flujos de audio para escenas](#scene-audio) · [Casos de Seed Audio 1.0](#seed-audio-1-0)

## 📑 Índice

| Caso | Categoría | Qué muestra | Tipo |
|---|---|---|---|
| [Generar un primer clip en ComfyUI](#case-22) | Flujos de audio para escenas | Conecta el nodo a una vista previa y genera una frase de diálogo. | Integration |
| [Diseñar un paisaje sonoro costero en Pippit](#case-23) | Flujos de audio para escenas | Da distintas prioridades a las olas, el viento y la música dentro de una sola instrucción. | Demo |
| [Escuchar un doblaje y un anuncio con marcas de tiempo](#case-24) | Flujos de audio para escenas | Compara cuándo entran las voces, los efectos y la música en ambos clips. | Demo |
| [Audio de seis hablantes para guiar video en Seedance](#case-1) | Casos de Seed Audio 1.0 | Cree un flujo de trabajo de vídeo centrado en el audio en el que el diálogo entre varios oradores y los efectos de fondo guíen la generación posterior del vídeo. | Tutorial |
| [Planificación de audio para historias multiclips](#case-2) | Casos de Seed Audio 1.0 | Pruebe si Seed-Audio 1.0 puede reducir los problemas de sincronización y coherencia en historias de vídeo de varios clips. | Evaluation |
| [Flujo Seedance con audio primero](#case-3) | Casos de Seed Audio 1.0 | Estructure un flujo de trabajo de tres pasos: genere audio, cree una imagen clave y luego use ambos como referencias Seedance. | Tutorial |
| [Diálogo de dos minutos con ambiente](#case-4) | Casos de Seed Audio 1.0 | Evalúe Seed-Audio 1.0 para escenas dramáticas de audio compactas con múltiples voces, ambiente y música de fondo. | Tutorial |
| [Diálogo de escena con guía de museo](#case-5) | Casos de Seed Audio 1.0 | Pruebe el razonamiento del lenguaje a nivel de escena donde Seed-Audio genera diálogo, entrega y voces distintas de los personajes. | Demo |
| [Flujo de MC con voz de referencia](#case-6) | Casos de Seed Audio 1.0 | Evalúe los flujos de trabajo de voz de referencia para MC recurrentes o narraciones de series antes de la generación de video posterior. | Tutorial |
| [Integración de locución y doblaje en Claude MCP](#case-7) | Casos de Seed Audio 1.0 | Evalúe Seed-Audio 1.0 como parte de un espacio de trabajo creativo nativo para asistentes para locución, clonación de voz y doblaje. | Integration |
| [Calidad de audio de referencia y límite en voces agudas](#case-8) | Casos de Seed Audio 1.0 | Evaluar el habla japonesa, el seguimiento de emociones, la precisión del audio de referencia y el riesgo de sonido sintético de tono alto. | Evaluation |
| [Motor de narración para historias sociales](#case-9) | Casos de Seed Audio 1.0 | Pruebe formatos de narración de historias sociales donde las publicaciones de texto se conviertan en entretenimiento con audio. | Demo |
| [Casting de voz de personaje guiado por imagen](#case-10) | Casos de Seed Audio 1.0 | Evalúe el audio de la imagen de referencia como un casting inicial de voces de personajes, no como una producción final de bloqueo de voz. | Evaluation |
| [Prueba de bajo coste para actuación de voz y foley](#case-11) | Casos de Seed Audio 1.0 | Evalúe Seed-Audio 1.0 como una capa de iteración de bajo costo para actuación de voz y foley antes de comprometerse con la generación de video. | Evaluation |
| [Montaje de música y efectos con Claude en Premiere](#case-12) | Casos de Seed Audio 1.0 | Separe música, efectos y voz en pases distintos, y deje que Claude monte el audio en Premiere sin perder el control manual del tiempo y los fundidos. | Tutorial |
| [Prueba de sincronía para comentario de combate con audio de referencia](#case-13) | Casos de Seed Audio 1.0 | Use una edición final de Seedance como referencia de Seed Audio, redacte un comentario cronometrado a partir de la acción y trate la alineación temporal como el riesgo principal de evaluación. | Evaluation |
| [Flujo de motion graphics con narración clonada](#case-14) | Casos de Seed Audio 1.0 | Clona tu propia voz con Seed Audio y usa esa narración como eje temporal para videos de motion graphics con texto, animación de formas, BGM y subtítulos. | Tutorial |
| [Prueba de voiceover para versión positiva reescrita por agente](#case-15) | Casos de Seed Audio 1.0 | Entrega a un agente un video existente, deja que reescriba el guion para un tono nuevo y usa Seed Audio para sintetizar un nuevo voiceover acorde antes de reconstruir las imágenes. | Evaluation |
| [Tráiler de aventura con Scenario MCP y una foto](#case-16) | Casos de Seed Audio 1.0 | usa un solo retrato y un único prompt de orquestación para que un workflow MCP en Codex/GPT genere varias escenas en Seedance, narración con Seed Audio, música y empaquetado final en una sola ejecución. | Integration |
| [Diseño sonoro de tráiler sincronizado al beat](#case-17) | Casos de Seed Audio 1.0 | bloquea primero personajes y stills, luego alinea los cortes del tráiler con los timestamps de la música y usa Seed Audio solo donde la narración o los acentos sonoros deban caer con precisión. | Tutorial |
| [Corto animado con dos imágenes y Seed Audio](#case-18) | Casos de Seed Audio 1.0 | trata una o dos imágenes de referencia como bloqueo visual, deja que Seed Audio aporte la música y usa Seedance para expandir el corto hasta un clip animado terminado. | Demo |
| [Comparativa TTS con el mismo clip](#case-19) | Casos de Seed Audio 1.0 | antes de fijar la pila TTS de producción, mantén el clip final sin cambios visuales y sustituye solo el audio para comparar emoción, acento y fuga de identidad entre Seed Audio y otros TTS. | Evaluation |
| [Referencia de interpretación audio-first en soundstage](#case-20) | Casos de Seed Audio 1.0 | describe ambiente, sonido de sala, comportamiento y diálogo como una sola escena en Seed Audio, y reutiliza el audio final junto con imágenes de personajes como referencia de interpretación para el modelo de video. | Tutorial |
| [Prueba del límite de soporte para diálogo en árabe](#case-21) | Casos de Seed Audio 1.0 | haz una prueba corta de diálogo o voiceover en árabe antes de comprometerte con Seed Audio en un pipeline de idioma no soportado, porque la versión actual puede fallar incluso si el resto del flujo funciona bien en idiomas compatibles. | Limit |

| Sección | Finalidad |
|---|---|
| [Inicio rápido](#quick-start) | Prueba una frase o envía una solicitud a la API. |
| [Repositorios relacionados](#related-repositories) | Consulta el repositorio de EvoLink MCP. |
| [Agradecimientos](#acknowledge) | Consultar los créditos y proponer correcciones. |

## 🔊 Flujos de audio para escenas
<a id="scene-audio"></a>

<a id="seed-audio-1-5-case-1"></a>
<a id="case-22"></a>
### Caso 22: [Generar un primer clip en ComfyUI](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (por [@byteplus-sa](https://github.com/byteplus-sa))

**Conecta el nodo a una vista previa y genera una frase de diálogo.**

BytePlus explica la generación desde texto y el acceso a las referencias, la traducción de vídeo y la separación de pistas.

![Nodo Seed Audio 1.5 en modo de texto a audio](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/byteplus-first-clip.png)

Tipo: Integration | Fecha: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
<a id="case-23"></a>
### Caso 23: [Diseñar un paisaje sonoro costero en Pippit](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (por [@Pippit](https://www.pippit.ai/))

**Da distintas prioridades a las olas, el viento y la música dentro de una sola instrucción.**

Pippit publica un ejemplo reproducible y una instrucción que sitúa las olas por delante de la música.

[![Reproducir la escena costera](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/coast.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/coast.mp4)

**Prompt público de Pippit:**

```
Waves break against the rocks. Wind rises, then softens. Keep the sea in front of a restrained musical backdrop.
```

*Fecha de consulta. La fuente no indica cuándo se publicó.*

Tipo: Demo | Fecha: 2026-11-28

---

<a id="seed-audio-1-5-case-3"></a>
<a id="case-24"></a>
### Caso 24: [Escuchar un doblaje y un anuncio con marcas de tiempo](https://popcraft.ai/models/seed-audio-1-5) (por [@Popcraft](https://popcraft.ai/))

**Compara cuándo entran las voces, los efectos y la música en ambos clips.**

Popcraft publica un vídeo con las capas sonoras rotuladas y un anuncio con varias voces y efectos organizados en el tiempo.

[![Reproducir el doblaje](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/video.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/video.mp4)

[![Escuchar el anuncio con marcas de tiempo](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/posters/audio.png)](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/Awesome-Seed-Audio-1.0-Guide-and-Usecases/assets/model-media/seed-audio-1.5/outputs/audio.mp3)

*Fecha de consulta. La fuente no indica cuándo se publicó.*

Tipo: Demo | Fecha: 2026-11-28

---


## 🗂 Casos de Seed Audio 1.0
<a id="seed-audio-1-0"></a>

[Ver los 21 casos de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md)

<a id="case-1"></a>
### Caso 1: [Audio de seis hablantes para guiar video en Seedance](https://x.com/gokayfem/status/2070429287950188547) (por [@gokayfem](https://x.com/gokayfem))

**Cree un flujo de trabajo de vídeo centrado en el audio en el que el diálogo entre varios oradores y los efectos de fondo guíen la generación posterior del vídeo.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-1)

Tipo: Tutorial | Fecha: 2026-06-26

---

<a id="case-2"></a>
### Caso 2: [Planificación de audio para historias multiclips](https://x.com/gavinpurcell/status/2070246132341727506) (por [@gavinpurcell](https://x.com/gavinpurcell))

**Pruebe si Seed-Audio 1.0 puede reducir los problemas de sincronización y coherencia en historias de vídeo de varios clips.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-2)

Tipo: Evaluation | Fecha: 2026-06-25

---

<a id="case-3"></a>
### Caso 3: [Flujo Seedance con audio primero](https://x.com/EvoLinkAi/status/2070722722217578562) (por [@EvoLinkAi](https://x.com/EvoLinkAi))

**Estructure un flujo de trabajo de tres pasos: genere audio, cree una imagen clave y luego use ambos como referencias Seedance.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-3)

Tipo: Tutorial | Fecha: 2026-06-27

---

<a id="case-4"></a>
### Caso 4: [Diálogo de dos minutos con ambiente](https://x.com/tarumainfo/status/2071255504907891186) (por [@tarumainfo](https://x.com/tarumainfo))

**Evalúe Seed-Audio 1.0 para escenas dramáticas de audio compactas con múltiples voces, ambiente y música de fondo.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-4)

Tipo: Tutorial | Fecha: 2026-06-28

---

<a id="case-5"></a>
### Caso 5: [Diálogo de escena con guía de museo](https://x.com/TomLikesRobots/status/2070923534449119424) (por [@TomLikesRobots](https://x.com/TomLikesRobots))

**Pruebe el razonamiento del lenguaje a nivel de escena donde Seed-Audio genera diálogo, entrega y voces distintas de los personajes.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-5)

Tipo: Demo | Fecha: 2026-06-27

---

<a id="case-6"></a>
### Caso 6: [Flujo de MC con voz de referencia](https://x.com/JPAI_HEAVEN/status/2070842306329227264) (por [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN))

**Evalúe los flujos de trabajo de voz de referencia para MC recurrentes o narraciones de series antes de la generación de video posterior.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-6)

Tipo: Tutorial | Fecha: 2026-06-27

---

<a id="case-7"></a>
### Caso 7: [Integración de locución y doblaje en Claude MCP](https://x.com/higgsfield/status/2070916672106680360) (por [@higgsfield](https://x.com/higgsfield))

**Evalúe Seed-Audio 1.0 como parte de un espacio de trabajo creativo nativo para asistentes para locución, clonación de voz y doblaje.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-7)

Tipo: Integration | Fecha: 2026-06-27

---

<a id="case-8"></a>
### Caso 8: [Calidad de audio de referencia y límite en voces agudas](https://x.com/genel_ai/status/2070438167019409582) (por [@genel_ai](https://x.com/genel_ai))

**Evaluar el habla japonesa, el seguimiento de emociones, la precisión del audio de referencia y el riesgo de sonido sintético de tono alto.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-8)

Tipo: Evaluation | Fecha: 2026-06-26

---

<a id="case-9"></a>
### Caso 9: [Motor de narración para historias sociales](https://twitter.com/deepwhitman/status/2071485165390704837) (por [@deepwhitman](https://x.com/deepwhitman))

**Pruebe formatos de narración de historias sociales donde las publicaciones de texto se conviertan en entretenimiento con audio.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-9)

Tipo: Demo | Fecha: 2026-06-29

---

<a id="case-10"></a>
### Caso 10: [Casting de voz de personaje guiado por imagen](https://x.com/tc50501/status/2070498347824337389) (por [@tc50501](https://x.com/tc50501))

**Evalúe el audio de la imagen de referencia como un casting inicial de voces de personajes, no como una producción final de bloqueo de voz.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-10)

Tipo: Evaluation | Fecha: 2026-06-26

---

<a id="case-11"></a>
### Caso 11: [Prueba de bajo coste para actuación de voz y foley](https://x.com/TomLikesRobots/status/2070288519684108353) (por [@TomLikesRobots](https://x.com/TomLikesRobots))

**Evalúe Seed-Audio 1.0 como una capa de iteración de bajo costo para actuación de voz y foley antes de comprometerse con la generación de video.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-11)

Tipo: Evaluation | Fecha: 2026-06-25

---

<a id="case-12"></a>
### Caso 12: [Montaje de música y efectos con Claude en Premiere](https://x.com/mattworkman/status/2076148989687181705) (por [@mattworkman](https://x.com/mattworkman))

**Separe música, efectos y voz en pases distintos, y deje que Claude monte el audio en Premiere sin perder el control manual del tiempo y los fundidos.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-12)

Tipo: Tutorial | Fecha: 2026-07-12

---

<a id="case-13"></a>
### Caso 13: [Prueba de sincronía para comentario de combate con audio de referencia](https://x.com/aimikoda/status/2076526254417735781) (por [@aimikoda](https://x.com/aimikoda))

**Use una edición final de Seedance como referencia de Seed Audio, redacte un comentario cronometrado a partir de la acción y trate la alineación temporal como el riesgo principal de evaluación.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-13)

Tipo: Evaluation | Fecha: 2026-07-13

---

<a id="case-14"></a>
### Caso 14: [Flujo de motion graphics con narración clonada](https://x.com/akiyoshisan/status/2077650497536987154) (por [@akiyoshisan](https://x.com/akiyoshisan))

**Clona tu propia voz con Seed Audio y usa esa narración como eje temporal para videos de motion graphics con texto, animación de formas, BGM y subtítulos.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-14)

Tipo: Tutorial | Fecha: 2026-07-16

---

<a id="case-15"></a>
### Caso 15: [Prueba de voiceover para versión positiva reescrita por agente](https://x.com/fabianstelzer/status/2077138756939727067) (por [@fabianstelzer](https://x.com/fabianstelzer))

**Entrega a un agente un video existente, deja que reescriba el guion para un tono nuevo y usa Seed Audio para sintetizar un nuevo voiceover acorde antes de reconstruir las imágenes.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-15)

Tipo: Evaluation | Fecha: 2026-07-14

---

<a id="case-16"></a>
### Caso 16: [Tráiler de aventura con Scenario MCP y una foto](https://x.com/emmanuel_2m/status/2078227114818707891) (por [@emmanuel_2m](https://x.com/emmanuel_2m))

**usa un solo retrato y un único prompt de orquestación para que un workflow MCP en Codex/GPT genere varias escenas en Seedance, narración con Seed Audio, música y empaquetado final en una sola ejecución.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-16)

Tipo: Integration | Fecha: 2026-07-17

---

<a id="case-17"></a>
### Caso 17: [Diseño sonoro de tráiler sincronizado al beat](https://x.com/maxescu/status/2078146037517312129) (por [@maxescu](https://x.com/maxescu))

**bloquea primero personajes y stills, luego alinea los cortes del tráiler con los timestamps de la música y usa Seed Audio solo donde la narración o los acentos sonoros deban caer con precisión.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-17)

Tipo: Tutorial | Fecha: 2026-07-17

---

<a id="case-18"></a>
### Caso 18: [Corto animado con dos imágenes y Seed Audio](https://x.com/Dani__oros/status/2077829108818657420) (por [@Dani__oros](https://x.com/Dani__oros))

**trata una o dos imágenes de referencia como bloqueo visual, deja que Seed Audio aporte la música y usa Seedance para expandir el corto hasta un clip animado terminado.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-18)

Tipo: Demo | Fecha: 2026-07-16

---

<a id="case-19"></a>
### Caso 19: [Comparativa TTS con el mismo clip](https://x.com/takareinhard/status/2079028004202918291) (por [@takareinhard](https://x.com/takareinhard))

**antes de fijar la pila TTS de producción, mantén el clip final sin cambios visuales y sustituye solo el audio para comparar emoción, acento y fuga de identidad entre Seed Audio y otros TTS.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-19)

Tipo: Evaluation | Fecha: 2026-07-20

---

<a id="case-20"></a>
### Caso 20: [Referencia de interpretación audio-first en soundstage](https://x.com/WriterMcG/status/2079351581460287890) (por [@WriterMcG](https://x.com/WriterMcG))

**describe ambiente, sonido de sala, comportamiento y diálogo como una sola escena en Seed Audio, y reutiliza el audio final junto con imágenes de personajes como referencia de interpretación para el modelo de video.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-20)

Tipo: Tutorial | Fecha: 2026-07-20

---

<a id="case-21"></a>
### Caso 21: [Prueba del límite de soporte para diálogo en árabe](https://x.com/tawleefai/status/2079626302835884345) (por [@tawleefai](https://x.com/tawleefai))

**haz una prueba corta de diálogo o voiceover en árabe antes de comprometerte con Seed Audio en un pipeline de idioma no soportado, porque la versión actual puede fallar incluso si el resto del flujo funciona bien en idiomas compatibles.**

[Caso de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md#case-21)

Tipo: Limit | Fecha: 2026-07-21

---

<a id="related-repositories"></a>
## Repositorios relacionados

[EvoLink MCP Plugin](https://github.com/Evolink-AI/mcp-plugin)

<a id="acknowledge"></a>
## 🙏 Agradecimientos

[@gokayfem](https://x.com/gokayfem), [@gavinpurcell](https://x.com/gavinpurcell), [@EvoLinkAi](https://x.com/EvoLinkAi), [@tarumainfo](https://x.com/tarumainfo), [@TomLikesRobots](https://x.com/TomLikesRobots), [@JPAI_HEAVEN](https://x.com/JPAI_HEAVEN), [@higgsfield](https://x.com/higgsfield), [@genel_ai](https://x.com/genel_ai), [@deepwhitman](https://x.com/deepwhitman), [@tc50501](https://x.com/tc50501), [@mattworkman](https://x.com/mattworkman), [@aimikoda](https://x.com/aimikoda), [@akiyoshisan](https://x.com/akiyoshisan), [@fabianstelzer](https://x.com/fabianstelzer), [@emmanuel_2m](https://x.com/emmanuel_2m), [@maxescu](https://x.com/maxescu), [@Dani__oros](https://x.com/Dani__oros), [@takareinhard](https://x.com/takareinhard), [@WriterMcG](https://x.com/WriterMcG), [@tawleefai](https://x.com/tawleefai), [@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

*Comunica enlaces rotos, errores de atribución o problemas de derechos en [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.5-Guide-and-Usecases/issues/new/choose).*
