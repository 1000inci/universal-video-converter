# 📝 Sürüm Geçmişi

Tüm önemli değişiklikler bu dosyada belgelenir.

Format [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) standardına uygundur ve proje [Semantic Versioning](https://semver.org/) kullanır.

## [Unreleased]

### Yapılacaklar
- Altyazı (SRT) gömme desteği
- Video kırpma/birleştirme
- Ses dili seçimi
- Sürükle-bırak desteği
- Çoklu dil arayüz (EN/TR/DE)

---

## [2.0.0] - 2025-01-15

### ✨ Yeni Özellikler
- 🎨 Modern koyu temalı GUI arayüzü
- 📊 Canlı yüzde ilerleme takibi (her dosya için ayrı %)
- ⏱️ Süre tahmini (geçen ve kalan)
- ⛔ İptal butonu (yarım kalan dosyalar otomatik silinir)
- 📋 Anlık log paneli (renkli, zaman damgalı)
- 📂 Toplu dosya/klasör ekleme

### 🔧 İyileştirmeler
- FFmpeg subprocess ile doğrudan iletişim
- Thread-safe UI güncellemeleri
- Daha detaylı hata mesajları
- UTF-8 encoding desteği

### 🐛 Düzeltmeler
- ttk.Progressbar layout hatası (Python 3.14)
- DeprecationWarning (`trace` → `trace_add`)
- Scale filtresinde çift sayı yuvarlama
- Türkçe karakter encoding sorunları

---

## [1.0.0] - 2025-01-10

### ✨ İlk Sürüm
- 9 farklı cihaz profili (LG, Samsung, Sony, Apple TV, iPhone, Android, YouTube, DVD, WebM)
- 3 kalite seviyesi (Fast, Normal, High)
- Komut satırı arayüzü (CLI)
- Toplu dönüştürme (batch)
- FFmpeg backend
- Cross-platform desteği (Windows, macOS, Linux)

---

## Versiyon Etiketleri

- **[MAJOR]** Geriye dönük uyumsuz değişiklikler
- **[MINOR]** Yeni özellikler (geriye dönük uyumlu)
- **[PATCH]** Hata düzeltmeleri

[Unreleased]: https://github.com/1000inci/universal-video-converter/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/1000inci/universal-video-converter/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/1000inci/universal-video-converter/releases/tag/v1.0.0
