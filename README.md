<div align="center">

# 🎬 Universal Video Converter

### Tüm Cihazlara Modern, Koyu Temalı Video Dönüştürücü

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-0078D7?style=for-the-badge)](https://github.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-Required-007808?style=for-the-badge&logo=ffmpeg)](https://ffmpeg.org/)

**MP4, MKV, AVI, MOV** dosyalarını LG, Samsung, Sony Smart TV'leri, iPhone, Android, YouTube, DVD ve daha fazlasına tek tıkla dönüştürün.

[Özellikler](#-özellikler) • [Kurulum](#-kurulum) • [Kullanım](#-kullanım) • [Ekran Görüntüleri](#-ekran-görüntüleri) • [Profiller](#-desteklenen-formatlar) • [Katkı](#-katkıda-bulunma)

</div>

---

## 📋 İçindekiler

- [Özellikler](#-özellikler)
- [Desteklenen Formatlar](#-desteklenen-formatlar)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Ekran Görüntüleri](#-ekran-görüntüleri)
- [Sıkça Sorulan Sorular](#-sıkça-sorulan-sorular)
- [Sorun Giderme](#-sorun-giderme)
- [Geliştirme](#-geliştirme)
- [Katkıda Bulunma](#-katkıda-bulunma)
- [Lisans](#-lisans)

---

## ✨ Özellikler

### 🎯 9 Farklı Cihaz Profili
- 📺 **Smart TV'ler**: LG, Samsung, Sony Bravia (4K destek)
- 📱 **Mobil**: iPhone, iPad, Android telefon/tablet
- 🍎 **Apple TV** ve macOS uyumlu
- ▶️ **YouTube/Vimeo** yüksek kalite (4K 60fps)
- 💿 **DVD** (MPEG-2 standart)
- 🌐 **WebM** (Web streaming için VP9 + Opus)

### 🎨 Modern GUI
- 🌑 **Koyu tema** — gözleri yormaz, modern tasarım
- 📊 **Canlı yüzde ilerleme** — her dosya için ayrı %
- ⏱️ **Süre tahmini** — geçen ve kalan süre
- ⛔ **İptal butonu** — istediğin zaman durdur
- 📂 **Sürükle-bırak** dosya/klasör desteği
- 📋 **Anlık log paneli** — tüm işlemleri canlı izle

### ⚡ Performans
- 🚀 **3 kalite seviyesi**: Hızlı, Normal, Yüksek
- 🔄 **Toplu dönüştürme** (batch) — tüm klasörü tek tıkla
- 📦 **Çoklu format** — bir dosyayı birden fazla formata aynı anda
- 🔧 **FFmpeg backend** — endüstri standardı kodlama

---

## 🎯 Desteklenen Formatlar

| Profil | Cihaz | Video Codec | Audio Codec | Çözünürlük | Format |
|--------|-------|-------------|-------------|------------|--------|
| `lg_tv` | 📺 LG Smart TV | H.264 | AAC | 1920×1080 | MP4 |
| `samsung_tv` | 📺 Samsung Smart TV | H.264 | AAC | 1920×1080 | MP4 |
| `sony_tv` | 📺 Sony Bravia 4K | H.265 | AAC | 3840×2160 | MP4 |
| `apple_tv` | 🍎 Apple TV | H.264 | AAC | 1920×1080 | MP4 |
| `iphone` | 📱 iPhone/iPad | H.264 | AAC | 1280×720 | MP4 |
| `android` | 🤖 Android | H.264 | AAC | 1280×720 | MP4 |
| `youtube` | ▶️ YouTube/Vimeo | H.264 | AAC | 3840×2160 | MP4 |
| `dvd` | 💿 DVD MPEG-2 | MPEG-2 | MP3 | 720×480 | MPEG |
| `webm` | 🌐 WebM | VP9 | Opus | 1920×1080 | WebM |

---

## 📦 Kurulum

### Ön Gereksinimler

| Yazılım | Sürüm | Açıklama |
|---------|-------|----------|
| Python | 3.10+ | [python.org](https://python.org) |
| FFmpeg | En son | [ffmpeg.org](https://ffmpeg.org/) |
| Pillow | En son | Logo ve görsel için |

### 1️⃣ FFmpeg Kurulumu

#### Windows
PowerShell'i **Yönetici** olarak açın ve aşağıdaki komutu tek seferde yapıştırın:

```powershell
$url="https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip"
$zip="$env:TEMP\ffmpeg.zip"
$dest="C:\ffmpeg"
Invoke-WebRequest -Uri $url -OutFile $zip -UseBasicParsing
Add-Type -AssemblyName System.IO.Compression.FileSystem
if(Test-Path $dest){Remove-Item $dest -Recurse -Force}
New-Item -ItemType Directory -Path $dest -Force | Out-Null
[System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $dest)
$binPath=(Get-ChildItem $dest -Recurse -Filter "ffmpeg.exe" | Select-Object -First 1).DirectoryName
$currentPath=[Environment]::GetEnvironmentVariable("Path","Machine")
if($currentPath -notlike "*$binPath*"){[Environment]::SetEnvironmentVariable("Path", "$currentPath;$binPath", "Machine")}
Remove-Item $zip -Force
Write-Host "✅ FFmpeg kuruldu! Komut istemini yeniden başlatın."
```

#### macOS
```bash
brew install ffmpeg
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update && sudo apt install ffmpeg -y
```

### 2️⃣ Projeyi Klonlayın

```bash
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter
```

### 3️⃣ Python Bağımlılıklarını Yükleyin

```bash
pip install -r requirements.txt
```

### 4️⃣ Kontrol

```bash
ffmpeg -version
python --version
```

---

## 🚀 Kullanım

### GUI Modu (Önerilen)

```bash
python video_converter_gui.py
```

Ekrandan istediğiniz dosyaları seçip dönüştürebilirsiniz.

### Komut Satırı Modu

#### Tek dosya, tek format
```bash
python universal_converter.py video.mp4 --profile lg_tv
```

#### Tek dosya, tüm formatlar
```bash
python universal_converter.py video.mp4
```

#### Klasördeki tüm dosyaları belirli formatlara
```bash
python universal_converter.py ./Videos --profile samsung_tv iphone
```

#### Yüksek kalitede YouTube hazırlık
```bash
python universal_converter.py video.mp4 --profile youtube --quality high
```

### Kalite Seçenekleri

| Seçenek | Açıklama | Süre | Boyut |
|---------|----------|------|-------|
| `fast` | ⚡ Hızlı, düşük kalite | 1-2 dk | Küçük |
| `normal` | ⏱️ Dengeli (varsayılan) | 2-5 dk | Orta |
| `high` | 🎬 Maksimum kalite | 5-15 dk | Büyük |

---

## 📸 Ekran Görüntüleri

### Ana Ekran
> 📷 _Ekran görüntüsü buraya eklenecek_

### Dönüştürme İşlemi
> 📷 _İlerleme paneli ekran görüntüsü_

---

## 🤔 Sıkça Sorulan Sorular

<details>
<summary><b>FFmpeg nedir? Neden gerekli?</b></summary>

FFmpeg, video/ses dönüştürme alanında endüstri standardı, açık kaynaklı bir araçtır. Bu uygulama dönüştürme işlemlerini FFmpeg üzerinden yapar.
</details>

<details>
<summary><b>Hangi giriş formatlarını destekler?</b></summary>

MP4, MKV, AVI, MOV, WMV, FLV, M4V ve FFmpeg'in desteklediği tüm formatlar.
</details>

<details>
<summary><b>Kaç dosyayı aynı anda dönüştürebilirim?</b></summary>

Sınır yok. Bir klasördeki tüm dosyaları toplu olarak dönüştürebilirsiniz.
</details>

<details>
<summary><b>Dönüştürme ne kadar sürer?</b></summary>

1 saatlik video için tahmini süreler (orta seviye PC):
- ⚡ Fast: 5-10 dakika
- ⏱️ Normal: 15-25 dakika
- 🎬 High: 30-60 dakika
</details>

<details>
<summary><b>Çıktı dosyası TV'de oynatılmıyor?</b></summary>

1. TV'nin desteklediği formatı kontrol edin
2. USB belleği FAT32 formatında biçimlendirin
3. TV yazılımını güncelleyin
4. `--quality fast` ile yeniden deneyin
</details>

---

## 🔧 Sorun Giderme

### `❌ FFmpeg bulunamadı`
- FFmpeg'i Path'e ekleyin
- Komut isteminde `ffmpeg -version` yazıp doğrulayın

### `❌ Dönüştürme çok yavaş`
- `--quality fast` kullanın
- Aynı anda çok fazla format seçmeyin

### `❌ ttk.Progressbar Layout hatası`
- Python sürümünüzü güncelleyin (3.10+)

### `❌ ImportError: PIL`
```bash
pip install Pillow
```

---

## 🛠️ Geliştirme

### Proje Yapısı

```
universal-video-converter/
├── video_converter_gui.py       # GUI uygulama
├── universal_converter.py        # CLI uygulama
├── requirements.txt              # Python bağımlılıkları
├── assets/
│   └── logo.png                  # Logo dosyası
├── docs/
│   └── INSTALL.md                # Detaylı kurulum
├── examples/
│   └── batch_convert.bat         # Örnek batch script
├── LICENSE                       # MIT Lisans
├── README.md                     # Bu dosya
└── .gitignore                    # Git ignore
```

### Yeni Profil Ekleme

`PROFILES` sözlüğüne yeni bir giriş ekleyin:

```python
"my_device": {
    "name": "🆕 My Device",
    "ext": ".mp4",
    "vcodec": "libx264",
    "acodec": "aac",
    "res": 1920,
    "fps": 30,
    "crf": 23
},
```

---

## 🤝 Katkıda Bulunma

Katkılarınız büyük memnuniyetle karşılanır! İşte nasıl yardımcı olabileceğiniz:

1. Repoyu **fork**'layın
2. Yeni bir **branch** oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi **commit**'leyin (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'inizi **push**'layın (`git push origin feature/yeni-ozellik`)
5. Bir **Pull Request** açın

### Bug Raporu

Bir hata mı buldunuz? [Issues](https://github.com/1000inci/universal-video-converter/issues) sekmesinden bildirin:
- Hangi sürümde olduğunuzu yazın
- Hatayı tekrar üretme adımlarını ekleyin
- Ekran görüntüsü/log paylaşın

---

## 📝 Yol Haritası

- [x] GUI arayüzü
- [x] Canlı ilerleme yüzdesi
- [x] İptal desteği
- [x] 9 cihaz profili
- [ ] Altyazı desteği (SRT gömme)
- [ ] Video kırpma/birleştirme
- [ ] Ses dili seçimi
- [ ] Sürükle-bırak desteği
- [ ] Dönüştürme geçmişi
- [ ] Hazır profil çoğaltma
- [ ] Çoklu dil desteği (EN/TR/DE)
- [ ] Otomatik güncelleme

---

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır.

```
Copyright (c) 2025 M.Acar

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 👤 Geliştirici

**M.Acar**

- 🐙 GitHub: [@1000inci](https://github.com/1000inci)

---

## ⭐ Destek

Bu proje işinize yaradıysa, lütfen ⭐ vermeyi unutmayın!

[![Star History Chart](https://api.star-history.com/svg?repos=1000inci/universal-video-converter&type=Date)](https://star-history.com/#1000inci/universal-video-converter&Date)

---

<div align="center">

**[⬆ Başa Dön](#-universal-video-converter)**

Made with ❤️ by [M.Acar](https://github.com/1000inci)

</div>
