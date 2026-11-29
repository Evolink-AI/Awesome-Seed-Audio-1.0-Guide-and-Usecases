<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Guide et cas d’usage

<a id="quick-start"></a>
## ⚡ Comment utiliser Seed Audio 1.5

1. Installez ou mettez à jour le pack BytePlus ModelArk dans ComfyUI. Suivez le guide du nœud pour configurer votre compte ModelArk pour Singapour.
2. Ajoutez **BytePlus Seed Audio 1.5**, choisissez **text to audio** et saisissez une réplique courte. Indiquez la voix, son interprétation et, selon la scène, l’ambiance, les effets ou la musique.
3. Reliez **audio** à **Preview Audio** ou **Save Audio**, lancez le flux et écoutez le résultat avant d’ajouter d’autres entrées.
4. Joignez des extraits autorisés et désignez les emplacements par `@audio1`, `@audio2`, etc. Pour une image de référence, joignez un portrait et décrivez la façon de parler du personnage.
5. Pour une vidéo existante, choisissez **video to audio** pour une nouvelle bande-son ou **video translation** pour le doublage. Utilisez **stem separation** pour isoler les pistes d’un mixage.
6. Pour le doublage, choisissez la langue cible et les sous-titres au besoin. Pour la séparation, indiquez le mixage et les pistes à extraire.

Copier ce prompt de départ

> A warm English voice says: "Welcome to creative sound."

[Ouvrir le guide du nœud BytePlus](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Consulter les 21 cas de Seed Audio 1.0](docs/seed-audio-1.0/README_fr.md)

## 🍌 Introduction

Seed Audio 1.5 permet de diriger ensemble les dialogues, l’ambiance, les effets et la musique. Ce guide réunit une première prise en main, des références et des exemples publics.

## 📊 Vue d’ensemble

- **3 cas sélectionnés de Seed Audio 1.5**. La sélection couvre la première génération, la mise en scène sonore, le doublage et le placement des sons dans le temps.
- Chaque cas indique la source, l’auteur, une action à reproduire, le type de preuve et la date.

> [!NOTE]
> La collection distingue les intégrations documentées des extraits déjà produits à écouter.

## 📑 Sommaire

| Cas | Quoi essayer |
|---|---|
| [Cas 1: Générer un premier extrait dans ComfyUI](#seed-audio-1-5-case-1) | Reliez le nœud à l’aperçu audio et générez une seule réplique. |
| [Cas 2: Créer une ambiance de bord de mer dans Pippit](#seed-audio-1-5-case-2) | Donnez des priorités différentes aux vagues, au vent et à la musique dans une seule consigne. |
| [Cas 3: Écouter un doublage et une publicité minutée](#seed-audio-1-5-case-3) | Comparez les moments où entrent les voix, les effets et la musique. |

<a id="scene-audio"></a>
## Flux de création sonore

<a id="seed-audio-1-5-case-1"></a>
### Cas 1: [Générer un premier extrait dans ComfyUI](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (par [@byteplus-sa](https://github.com/byteplus-sa))

**Reliez le nœud à l’aperçu audio et générez une seule réplique.**

BytePlus décrit la génération à partir de texte et le passage aux références, à la traduction vidéo ou à la séparation des pistes.

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### Cas 2: [Créer une ambiance de bord de mer dans Pippit](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (par [@Pippit](https://www.pippit.ai/))

**Donnez des priorités différentes aux vagues, au vent et à la musique dans une seule consigne.**

Pippit publie un extrait à écouter et une consigne qui place les vagues au premier plan.

[Lire la scène de bord de mer](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*Date de consultation. La source ne précise pas la date de publication.*

---

<a id="seed-audio-1-5-case-3"></a>
### Cas 3: [Écouter un doublage et une publicité minutée](https://popcraft.ai/models/seed-audio-1-5) (par [@Popcraft](https://popcraft.ai/))

**Comparez les moments où entrent les voix, les effets et la musique.**

Popcraft montre un doublage dont les couches sont annotées à l’écran et un exemple publicitaire qui répartit les voix et les effets dans le temps.

[Lire l’exemple de doublage](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [Écouter la publicité minutée](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*Date de consultation. La source ne précise pas la date de publication.*

---

## Archives de Seed Audio 1.0

[Consulter les 21 cas de Seed Audio 1.0](docs/seed-audio-1.0/README_fr.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_fr.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_fr.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_fr.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_fr.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_fr.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_fr.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_fr.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_fr.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_fr.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_fr.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_fr.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_fr.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_fr.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_fr.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_fr.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_fr.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_fr.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_fr.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_fr.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_fr.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_fr.md#case-21)

## Dépôts associés

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 Remerciements

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

Signalez les liens cassés, les erreurs de crédit ou les questions de droits via [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
