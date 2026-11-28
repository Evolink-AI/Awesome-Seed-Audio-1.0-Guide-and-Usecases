<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Guia e casos de uso

<a id="quick-start"></a>
## ⚡ Como usar o Seed Audio 1.5

1. Instale ou atualize o pacote BytePlus ModelArk no ComfyUI e siga o guia do nó para configurar sua conta ModelArk para Singapura.
2. Adicione **BytePlus Seed Audio 1.5**, selecione **text to audio** e escreva uma fala curta. Descreva a voz e a interpretação. Inclua ambiência, efeitos ou música conforme a cena.
3. Conecte **audio** a **Preview Audio** ou **Save Audio**, execute e ouça o resultado antes de adicionar mais entradas.
4. Anexe áudios autorizados e indique `@audio1`, `@audio2` e assim por diante. Para usar uma imagem, anexe o retrato do personagem e descreva a fala.
5. Para um vídeo existente, use **video to audio** para criar uma trilha ou **video translation** para dublar. Use **stem separation** para separar as faixas de uma mixagem.
6. Na dublagem, escolha o idioma de destino e solicite legendas se necessário. Para separar faixas, forneça uma mixagem e nomeie as faixas a extrair.

Copie este prompt para começar

> A warm English voice says: "Welcome to creative sound."

[Abrir o guia do nó da BytePlus](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Ver os 21 casos do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md)

## 🍌 Introdução

Use o Seed Audio 1.5 para dirigir falas, ambiência, efeitos e música em uma cena. O guia reúne os primeiros passos, entradas de referência e exemplos públicos.

## 📊 Visão geral

- **3 casos selecionados do Seed Audio 1.5**. Inclui a primeira geração, direção sonora, dublagem e entradas marcadas no tempo.
- Cada caso informa fonte, autoria, ação prática, tipo de evidência e data.

> [!NOTE]
> Os casos incluem integrações reproduzíveis e demonstrações gravadas para escuta.

## 📑 Índice

| Caso | O que experimentar |
|---|---|
| [Caso 1: Gerar um primeiro clipe no ComfyUI](#seed-audio-1-5-case-1) | Conecte o nó à prévia de áudio e gere uma fala. |
| [Caso 2: Criar uma paisagem sonora costeira no Pippit](#seed-audio-1-5-case-2) | Dê prioridades diferentes às ondas, ao vento e à música na mesma instrução. |
| [Caso 3: Ouvir uma dublagem e um anúncio cronometrado](#seed-audio-1-5-case-3) | Compare os momentos em que entram as vozes, os efeitos e a música. |

<a id="scene-audio"></a>
## Fluxos de áudio para cenas

<a id="seed-audio-1-5-case-1"></a>
### Caso 1: [Gerar um primeiro clipe no ComfyUI](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (por [@byteplus-sa](https://github.com/byteplus-sa))

**Conecte o nó à prévia de áudio e gere uma fala.**

A BytePlus descreve a geração por texto e como alternar para referências, tradução de vídeo ou separação de faixas.

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### Caso 2: [Criar uma paisagem sonora costeira no Pippit](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (por [@Pippit](https://www.pippit.ai/))

**Dê prioridades diferentes às ondas, ao vento e à música na mesma instrução.**

O Pippit oferece um exemplo para ouvir e um prompt que põe as ondas em primeiro plano.

[Reproduzir a cena costeira](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*Data de consulta. A fonte não indica a data de publicação.*

---

<a id="seed-audio-1-5-case-3"></a>
### Caso 3: [Ouvir uma dublagem e um anúncio cronometrado](https://popcraft.ai/models/seed-audio-1-5) (por [@Popcraft](https://popcraft.ai/))

**Compare os momentos em que entram as vozes, os efeitos e a música.**

A Popcraft mostra um vídeo com as camadas identificadas e um anúncio com vozes e efeitos distribuídos em uma linha do tempo.

[Reproduzir a dublagem](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [Ouvir o anúncio com marcações de tempo](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*Data de consulta. A fonte não indica a data de publicação.*

---

## Arquivo do Seed Audio 1.0

[Ver os 21 casos do Seed Audio 1.0](docs/seed-audio-1.0/README_pt.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_pt.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_pt.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_pt.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_pt.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_pt.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_pt.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_pt.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_pt.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_pt.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_pt.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_pt.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_pt.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_pt.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_pt.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_pt.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_pt.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_pt.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_pt.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_pt.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_pt.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_pt.md#case-21)

## Repositórios relacionados

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 Agradecimentos

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

Relate links quebrados, créditos incorretos ou questões de direitos em [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
