<div align="center">

<a href="https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

[![English](https://img.shields.io/badge/English-111111)](README.md) [![Español](https://img.shields.io/badge/Espa%C3%B1ol-ffb703)](README_es.md) [![Português](https://img.shields.io/badge/Portugu%C3%AAs-2a9d8f)](README_pt.md) [![日本語](https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-52b788)](README_ja.md) [![한국어](https://img.shields.io/badge/%ED%95%9C%EA%B5%AD%EC%96%B4-4ea8de)](README_ko.md) [![Deutsch](https://img.shields.io/badge/Deutsch-f4a261)](README_de.md) [![Français](https://img.shields.io/badge/Fran%C3%A7ais-e76f51)](README_fr.md) [![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-d62828)](README_tr.md) [![繁體中文](https://img.shields.io/badge/%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-8338ec)](README_zh-TW.md) [![简体中文](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-ef476f)](README_zh-CN.md) [![Русский](https://img.shields.io/badge/%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-577590)](README_ru.md)

</div>

# Seed Audio 1.5 · Kılavuz ve kullanım örnekleri

<a id="quick-start"></a>
## ⚡ Seed Audio 1.5 nasıl kullanılır

1. ComfyUI içinde BytePlus ModelArk düğüm paketini kurun veya güncelleyin. Kılavuzu izleyerek ModelArk hesabınızı Singapur bölgesi için yapılandırın.
2. **BytePlus Seed Audio 1.5** düğümünü ekleyin, **text to audio** seçin ve kısa bir replik yazın. Sesi ve söyleyişi tarif edin. Gerektiğinde ortam sesi, efekt veya müzik ekleyin.
3. **audio** çıkışını **Preview Audio** ya da **Save Audio** düğümüne bağlayıp çalıştırın. Başka girdiler eklemeden önce sonucu dinleyin.
4. İzinli ses kayıtlarını ekleyip `@audio1`, `@audio2` gibi yuvaları belirtin. Görsel referans için bir karakter resmi ekleyip nasıl konuşacağını anlatın.
5. Mevcut videoya yeni ses üretmek için **video to audio**, başka dile dublaj için **video translation** kullanın. Karışımdaki kanalları ayırmak için **stem separation** seçin.
6. Dublajda hedef dili seçin, gerekirse altyazı isteyin. Kanal ayırmada karışımı verip çıkarılacak kanalları yazın.

Başlangıç için bu istemi kopyalayın

> A warm English voice says: "Welcome to creative sound."

[BytePlus düğüm kılavuzunu aç](https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/) · [Seed Audio 1.0 için 21 vakanın tümünü gör](docs/seed-audio-1.0/README_tr.md)

## 🍌 Giriş

Seed Audio 1.5 ile diyalog, ortam sesi, efekt ve müzik tek sahnede yönetilebilir. Kılavuz ilk çalıştırmayı, referansları ve açık örnekleri toplar.

## 📊 Genel bakış

- **3 seçilmiş Seed Audio 1.5 vakası**. İlk ses üretimi, sahne tasarımı, dublaj ve zamanlama örneklerini kapsar.
- Her vaka kaynak, yapımcı, uygulanabilir öneri, kanıt türü ve tarih içerir.

> [!NOTE]
> Belgelenmiş entegrasyonlar ve önceden kaydedilmiş dinleme örnekleri ayrı kanıt türleridir.

## 📑 İçindekiler

| Vaka | Neyi denemeli |
|---|---|
| [Vaka 1: ComfyUI ile ilk ses klibini üretme](#seed-audio-1-5-case-1) | Düğümü ses önizlemesine bağlayıp tek bir replik üretin. |
| [Vaka 2: Pippit ile kıyı sesi tasarlama](#seed-audio-1-5-case-2) | Dalgalara, rüzgâra ve müziğe aynı talimatta ayrı öncelikler verin. |
| [Vaka 3: Dublaj ve zamanlanmış reklamı dinleme](#seed-audio-1-5-case-3) | Seslerin, efektlerin ve müziğin hangi anlarda girdiğini karşılaştırın. |

<a id="scene-audio"></a>
## Sahne sesi iş akışları

<a id="seed-audio-1-5-case-1"></a>
### Vaka 1: [ComfyUI ile ilk ses klibini üretme](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk/releases/tag/v0.13.0) (yazar [@byteplus-sa](https://github.com/byteplus-sa))

**Düğümü ses önizlemesine bağlayıp tek bir replik üretin.**

BytePlus, metinden ses üretimini ve referans, video çevirisi veya kanal ayırma seçeneklerine geçişi anlatıyor.

Type: Integration | Date: 2026-11-26

---

<a id="seed-audio-1-5-case-2"></a>
### Vaka 2: [Pippit ile kıyı sesi tasarlama](https://www.pippit.ai/tools/seed-audio-1-5-cinematic) (yazar [@Pippit](https://www.pippit.ai/))

**Dalgalara, rüzgâra ve müziğe aynı talimatta ayrı öncelikler verin.**

Pippit, dalgaları öne çıkaran dinlenebilir bir sahne ve ona ait talimatı paylaşıyor.

[Kıyı sahnesini oynat](https://p16-seeyou-useast5.capcutcdn-us.com/tos-useast5-i-2zwwjm3azk-tx/c13196fe2d6e48f38ff14acc609e0ad8~tplv-2zwwjm3azk-image.image)

Type: Demo | Date: 2026-11-28

*İnceleme tarihi. Kaynak, yayın tarihini belirtmiyor.*

---

<a id="seed-audio-1-5-case-3"></a>
### Vaka 3: [Dublaj ve zamanlanmış reklamı dinleme](https://popcraft.ai/models/seed-audio-1-5) (yazar [@Popcraft](https://popcraft.ai/))

**Seslerin, efektlerin ve müziğin hangi anlarda girdiğini karşılaştırın.**

Popcraft, ses katmanlarının işaretlendiği bir dublaj videosu ve efektleri zaman çizelgesine yerleştiren bir reklam yayımlıyor.

[Dublaj örneğini oynat](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/dubbing-example.mp4) · [Zamanlanmış reklamı dinle](https://cdn.popcraft.ai/static/models/seed-audio-1-5/assets/timestamp-example.mp3)

Type: Demo | Date: 2026-11-28

*İnceleme tarihi. Kaynak, yayın tarihini belirtmiyor.*

---

## Seed Audio 1.0 arşivi

[Seed Audio 1.0 için 21 vakanın tümünü gör](docs/seed-audio-1.0/README_tr.md)

<a id="case-1"></a>[1](docs/seed-audio-1.0/README_tr.md#case-1) · <a id="case-2"></a>[2](docs/seed-audio-1.0/README_tr.md#case-2) · <a id="case-3"></a>[3](docs/seed-audio-1.0/README_tr.md#case-3) · <a id="case-4"></a>[4](docs/seed-audio-1.0/README_tr.md#case-4) · <a id="case-5"></a>[5](docs/seed-audio-1.0/README_tr.md#case-5) · <a id="case-6"></a>[6](docs/seed-audio-1.0/README_tr.md#case-6) · <a id="case-7"></a>[7](docs/seed-audio-1.0/README_tr.md#case-7)

<a id="case-8"></a>[8](docs/seed-audio-1.0/README_tr.md#case-8) · <a id="case-9"></a>[9](docs/seed-audio-1.0/README_tr.md#case-9) · <a id="case-10"></a>[10](docs/seed-audio-1.0/README_tr.md#case-10) · <a id="case-11"></a>[11](docs/seed-audio-1.0/README_tr.md#case-11) · <a id="case-12"></a>[12](docs/seed-audio-1.0/README_tr.md#case-12) · <a id="case-13"></a>[13](docs/seed-audio-1.0/README_tr.md#case-13) · <a id="case-14"></a>[14](docs/seed-audio-1.0/README_tr.md#case-14)

<a id="case-15"></a>[15](docs/seed-audio-1.0/README_tr.md#case-15) · <a id="case-16"></a>[16](docs/seed-audio-1.0/README_tr.md#case-16) · <a id="case-17"></a>[17](docs/seed-audio-1.0/README_tr.md#case-17) · <a id="case-18"></a>[18](docs/seed-audio-1.0/README_tr.md#case-18) · <a id="case-19"></a>[19](docs/seed-audio-1.0/README_tr.md#case-19) · <a id="case-20"></a>[20](docs/seed-audio-1.0/README_tr.md#case-20) · <a id="case-21"></a>[21](docs/seed-audio-1.0/README_tr.md#case-21)

## İlgili depolar

[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)

<a id="acknowledge"></a>
## 🙏 Teşekkür

[@byteplus-sa](https://github.com/byteplus-sa), [@Pippit](https://www.pippit.ai/), [@Popcraft](https://popcraft.ai/)

Çalışmayan bağlantıları, yanlış atıfları ve hak sorunlarını şuradan bildirin [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).
