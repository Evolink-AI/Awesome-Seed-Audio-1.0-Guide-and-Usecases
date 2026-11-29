<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · 사용 가이드와 사례

<a id="quick-start"></a>
## ⚡ Seed Audio 1.5 사용 방법

1. ComfyUI에서 BytePlus ModelArk 노드 팩을 설치하거나 업데이트합니다. 노드 가이드에 따라 ModelArk 계정을 싱가포르 리전으로 설정합니다.
2. **BytePlus Seed Audio 1.5**를 추가하고 **text to audio**를 선택한 뒤 짧은 대사를 입력합니다. 말투와 전달 방식을 정하고 필요한 경우 배경음, 효과음, 음악을 설명합니다.
3. **audio**를 **Preview Audio** 또는 **Save Audio**에 연결하고 실행합니다. 입력을 더하기 전에 결과를 들어 봅니다.
4. 사용 권한이 있는 참조 오디오를 첨부하고 `@audio1`, `@audio2`처럼 지정합니다. 이미지를 참고하려면 인물 이미지 한 장을 첨부하고 말하는 방식을 설명합니다.
5. 기존 영상에 새 사운드트랙을 만들려면 **video to audio**, 다른 언어로 더빙하려면 **video translation**을 선택합니다. 믹스에서 개별 트랙을 얻으려면 **stem separation**을 사용합니다.
6. 더빙할 때는 대상 언어를 선택하고 필요하면 자막을 요청합니다. 스템 분리에는 믹스와 추출할 트랙을 지정합니다.

이 프롬프트로 시작하기

> A warm English voice says: "Welcome to creative sound."

[BytePlus 노드 가이드 열기](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Seed Audio 1.0 사례 21개 모두 보기](docs/seed-audio-1.0/README_ko.md)

## 🍌 소개

Seed Audio 1.5를 사용하면 대사, 배경음, 효과음, 음악을 한 장면 안에서 연출할 수 있습니다. 첫 실행, 참조 입력, 더빙과 공개 사례를 정리했습니다.

## 📊 개요

- **3 개의 Seed Audio 1.5 사례**. 첫 생성, 장면의 사운드 연출, 더빙, 타임코드 제어를 다룹니다.
- 각 사례에는 출처, 제작자, 적용 방법, 근거 유형과 날짜가 있습니다.

> [!NOTE]
> 실행 가능한 연동 워크플로와 이미 녹음된 공개 예시의 근거를 구분했습니다.

## 📑 목차

| 사례 | 시도해 볼 작업 |
|---|---|
| [사례 1: ComfyUI에서 첫 오디오 클립 만들기](#seed-audio-1-5-case-1) | 노드를 오디오 미리보기에 연결해 한 줄의 대사를 생성합니다. |
| [사례 2: Pippit에서 해안의 소리 연출하기](#seed-audio-1-5-case-2) | 하나의 지시에서 파도, 바람, 음악의 우선순위를 정합니다. |
| [사례 3: 더빙과 타임코드 광고 들어 보기](#seed-audio-1-5-case-3) | 두 예시에서 대사, 효과음과 음악이 각각 언제 들어오는지 비교합니다. |

<a id="scene-audio"></a>
## 장면 오디오 워크플로

<a id="seed-audio-1-5-case-1"></a>
### 사례 1: [ComfyUI에서 첫 오디오 클립 만들기](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (작성자 [@byteplus-sa](https://github.com/byteplus-sa))

**노드를 오디오 미리보기에 연결해 한 줄의 대사를 생성합니다.**

BytePlus 문서는 텍스트 생성과 참조 입력, 영상 번역, 스템 분리 모드 전환을 설명합니다.

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### 사례 2: [Pippit에서 해안의 소리 연출하기](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (작성자 [@Pippit](https://www.pippit.ai/))

**하나의 지시에서 파도, 바람, 음악의 우선순위를 정합니다.**

Pippit은 파도 소리를 전면에 둔 재생 가능한 예시와 프롬프트를 제공합니다.

[해안 장면 재생](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*확인 날짜입니다. 출처에 게시일이 표시되지 않습니다.*

---

<a id="seed-audio-1-5-case-3"></a>
### 사례 3: [더빙과 타임코드 광고 들어 보기](https://popcraft.ai/models/seed-audio-1-5) (작성자 [@Popcraft](https://popcraft.ai/))

**두 예시에서 대사, 효과음과 음악이 각각 언제 들어오는지 비교합니다.**

Popcraft의 더빙 영상에는 음원 구성 표시가 있고, 광고는 여러 목소리와 효과가 시간에 맞춰 배치되는 예를 보여 줍니다.

[더빙 예시 재생](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [타임코드 광고 재생](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*확인 날짜입니다. 출처에 게시일이 표시되지 않습니다.*

---

## Seed Audio 1.0 보관함

[Seed Audio 1.0 사례 21개 모두 보기](docs/seed-audio-1.0/README_ko.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_ko.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_ko.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_ko.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_ko.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_ko.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_ko.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_ko.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_ko.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_ko.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_ko.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_ko.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_ko.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_ko.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_ko.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_ko.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_ko.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_ko.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_ko.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_ko.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_ko.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_ko.md#case-21)

## 관련 저장소

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 감사의 말

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

깨진 링크, 잘못된 출처 표기 또는 권리 문제는 다음에 알려 주세요 [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
