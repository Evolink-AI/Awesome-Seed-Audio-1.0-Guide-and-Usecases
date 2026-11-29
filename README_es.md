<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Guía y casos de uso

<a id="quick-start"></a>
## ⚡ Cómo usar Seed Audio 1.5

1. Instala o actualiza el paquete BytePlus ModelArk en ComfyUI. Configura tu cuenta ModelArk para Singapur según la guía del nodo.
2. Añade **BytePlus Seed Audio 1.5**, selecciona **text to audio** y escribe una frase breve. Describe la voz, su interpretación y, si hace falta, el ambiente, los efectos o la música.
3. Conecta **audio** a **Preview Audio** o **Save Audio**. Ejecuta el flujo y escucha el resultado antes de añadir más entradas.
4. Adjunta audios de referencia autorizados e indica `@audio1`, `@audio2`, etc. Para usar una imagen, adjunta un retrato y describe cómo debe hablar el personaje.
5. Con un vídeo existente, usa **video to audio** para crear una banda sonora o **video translation** para doblarlo. Usa **stem separation** para separar pistas de una mezcla.
6. Para doblar, elige el idioma de destino y los subtítulos si hacen falta. Para separar pistas, aporta una mezcla e indica cuáles quieres extraer.

Copia este prompt para empezar

> A warm English voice says: "Welcome to creative sound."

[Abrir la guía del nodo BytePlus](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Ver los 21 casos de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md)

## 🍌 Introducción

Seed Audio 1.5 permite dirigir el diálogo, el ambiente, los efectos y la música de una escena. La guía reúne los primeros pasos, el uso de referencias y ejemplos públicos.

## 📊 Resumen

- **3 casos seleccionados de Seed Audio 1.5**. Incluye la primera generación, la dirección del sonido, el doblaje y las entradas marcadas en el tiempo.
- Cada caso identifica la fuente, la autoría, una acción útil, el tipo de prueba y su fecha.

> [!NOTE]
> La selección distingue las integraciones reproducibles de los ejemplos ya grabados.

## 📑 Índice

| Caso | Qué probar |
|---|---|
| [Caso 1: Generar un primer clip en ComfyUI](#seed-audio-1-5-case-1) | Conecta el nodo a una vista previa y genera una frase de diálogo. |
| [Caso 2: Diseñar un paisaje sonoro costero en Pippit](#seed-audio-1-5-case-2) | Da distintas prioridades a las olas, el viento y la música dentro de una sola instrucción. |
| [Caso 3: Escuchar un doblaje y un anuncio con marcas de tiempo](#seed-audio-1-5-case-3) | Compara cuándo entran las voces, los efectos y la música en ambos clips. |

<a id="scene-audio"></a>
## Flujos de audio para escenas

<a id="seed-audio-1-5-case-1"></a>
### Caso 1: [Generar un primer clip en ComfyUI](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (por [@byteplus-sa](https://github.com/byteplus-sa))

**Conecta el nodo a una vista previa y genera una frase de diálogo.**

BytePlus explica la generación desde texto y el acceso a las referencias, la traducción de vídeo y la separación de pistas.

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### Caso 2: [Diseñar un paisaje sonoro costero en Pippit](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (por [@Pippit](https://www.pippit.ai/))

**Da distintas prioridades a las olas, el viento y la música dentro de una sola instrucción.**

Pippit publica un ejemplo reproducible y una instrucción que sitúa las olas por delante de la música.

[Reproducir la escena costera](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*Fecha de consulta. La fuente no indica cuándo se publicó.*

---

<a id="seed-audio-1-5-case-3"></a>
### Caso 3: [Escuchar un doblaje y un anuncio con marcas de tiempo](https://popcraft.ai/models/seed-audio-1-5) (por [@Popcraft](https://popcraft.ai/))

**Compara cuándo entran las voces, los efectos y la música en ambos clips.**

Popcraft publica un vídeo con las capas sonoras rotuladas y un anuncio con varias voces y efectos organizados en el tiempo.

[Reproducir el doblaje](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [Escuchar el anuncio con marcas de tiempo](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*Fecha de consulta. La fuente no indica cuándo se publicó.*

---

## Archivo de Seed Audio 1.0

[Ver los 21 casos de Seed Audio 1.0](docs/seed-audio-1.0/README_es.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_es.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_es.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_es.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_es.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_es.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_es.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_es.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_es.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_es.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_es.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_es.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_es.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_es.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_es.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_es.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_es.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_es.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_es.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_es.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_es.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_es.md#case-21)

## Repositorios relacionados

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 Agradecimientos

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

Comunica enlaces rotos, errores de atribución o problemas de derechos en [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
