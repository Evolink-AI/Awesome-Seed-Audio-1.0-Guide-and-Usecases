<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Anleitung und Anwendungsfälle

<a id="quick-start"></a>
## ⚡ So verwenden Sie Seed Audio 1.5

1. Installieren oder aktualisieren Sie das BytePlus-ModelArk-Paket in ComfyUI. Richten Sie Ihr ModelArk-Konto nach der Anleitung für Singapur ein.
2. Fügen Sie **BytePlus Seed Audio 1.5** hinzu und wählen Sie **text to audio**. Geben Sie eine kurze Dialogzeile ein und beschreiben Sie Stimme, Vortrag und bei Bedarf Umgebung, Effekte oder Musik.
3. Verbinden Sie **audio** mit **Preview Audio** oder **Save Audio** und führen Sie den Ablauf aus. Hören Sie das Ergebnis an, bevor Sie weitere Eingaben hinzufügen.
4. Hängen Sie freigegebene Referenzaufnahmen an und geben Sie `@audio1`, `@audio2` usw. an. Für eine Bildreferenz fügen Sie ein Charakterbild hinzu und beschreiben die Sprechweise.
5. Verwenden Sie **video to audio** für eine neue Tonspur zu einem vorhandenen Video oder **video translation** zum Synchronisieren. Nutzen Sie **stem separation**, um die Spuren eines Mixes zu trennen.
6. Wählen Sie beim Synchronisieren die Zielsprache und bei Bedarf Untertitel. Geben Sie zur Spurtrennung einen Mix und die gewünschten Spuren an.

Diesen Startprompt kopieren

> A warm English voice says: "Welcome to creative sound."

[BytePlus-Anleitung zum Knoten öffnen](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Alle 21 Fälle von Seed Audio 1.0 ansehen](docs/seed-audio-1.0/README_de.md)

## 🍌 Einführung

Mit Seed Audio 1.5 lassen sich Dialog, Umgebung, Effekte und Musik in einer Szene gemeinsam gestalten. Der Leitfaden zeigt erste Schritte, Referenzen und öffentliche Beispiele.

## 📊 Überblick

- **3 ausgewählte Fälle zu Seed Audio 1.5**. Die Auswahl reicht vom ersten Clip über die Tongestaltung bis zu Synchronisation und zeitgesteuerten Einsätzen.
- Zu jedem Fall finden Sie Quelle, Urheber, Handlungshinweis, Belegart und Datum.

> [!NOTE]
> Die Sammlung unterscheidet nachvollziehbare Integrationen und vorproduzierte Hörbeispiele.

## 📑 Inhalt

| Fall | Was Sie ausprobieren können |
|---|---|
| [Fall 1: Einen ersten Clip in ComfyUI erzeugen](#seed-audio-1-5-case-1) | Verbinden Sie den Knoten mit der Hörvorschau und erzeugen Sie eine Dialogzeile. |
| [Fall 2: Eine Küstenkulisse in Pippit gestalten](#seed-audio-1-5-case-2) | Legen Sie in einer Anweisung fest, wie laut Wellen, Wind und Musik im Verhältnis sein sollen. |
| [Fall 3: Synchronisation und zeitgesteuerte Werbung anhören](#seed-audio-1-5-case-3) | Vergleichen Sie die Einsätze von Stimmen, Effekten und Musik in beiden Beispielen. |

<a id="scene-audio"></a>
## Arbeitsabläufe für Szenenton

<a id="seed-audio-1-5-case-1"></a>
### Fall 1: [Einen ersten Clip in ComfyUI erzeugen](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (von [@byteplus-sa](https://github.com/byteplus-sa))

**Verbinden Sie den Knoten mit der Hörvorschau und erzeugen Sie eine Dialogzeile.**

BytePlus beschreibt die Erzeugung aus Text und den Wechsel zu Referenzen, Videoübersetzung oder Spurtrennung.

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### Fall 2: [Eine Küstenkulisse in Pippit gestalten](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (von [@Pippit](https://www.pippit.ai/))

**Legen Sie in einer Anweisung fest, wie laut Wellen, Wind und Musik im Verhältnis sein sollen.**

Pippit zeigt eine abspielbare Szene mit Wellen im Vordergrund und veröffentlicht die passende Anweisung.

[Küstenszene abspielen](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*Abrufdatum. Die Quelle nennt kein Veröffentlichungsdatum.*

---

<a id="seed-audio-1-5-case-3"></a>
### Fall 3: [Synchronisation und zeitgesteuerte Werbung anhören](https://popcraft.ai/models/seed-audio-1-5) (von [@Popcraft](https://popcraft.ai/))

**Vergleichen Sie die Einsätze von Stimmen, Effekten und Musik in beiden Beispielen.**

Popcraft zeigt ein Video mit beschrifteten Tonebenen und einen Werbeclip mit zeitlich angeordneten Stimmen und Effekten.

[Synchronbeispiel abspielen](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [Zeitgesteuerten Werbeclip abspielen](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*Abrufdatum. Die Quelle nennt kein Veröffentlichungsdatum.*

---

## Archiv für Seed Audio 1.0

[Alle 21 Fälle von Seed Audio 1.0 ansehen](docs/seed-audio-1.0/README_de.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_de.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_de.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_de.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_de.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_de.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_de.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_de.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_de.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_de.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_de.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_de.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_de.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_de.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_de.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_de.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_de.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_de.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_de.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_de.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_de.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_de.md#case-21)

## Verwandte Repositories

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 Danksagung

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

Melden Sie defekte Links, falsche Zuordnungen oder Rechtefragen unter [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
