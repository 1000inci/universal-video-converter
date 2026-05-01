# 📦 Detaylı Kurulum Rehberi

Bu rehber, **Universal Video Converter**'ı sıfırdan kurmak için gereken tüm adımları içerir.

## 📋 İçindekiler

- [Sistem Gereksinimleri](#sistem-gereksinimleri)
- [Windows Kurulumu](#windows-kurulumu)
- [macOS Kurulumu](#macos-kurulumu)
- [Linux Kurulumu](#linux-kurulumu)
- [Doğrulama](#doğrulama)
- [Sorun Giderme](#sorun-giderme)

---

## Sistem Gereksinimleri

| Bileşen | Minimum | Önerilen |
|---------|---------|----------|
| İşletim Sistemi | Windows 10, macOS 10.14, Ubuntu 18.04 | Windows 11, macOS 13+, Ubuntu 22.04 |
| Python | 3.10 | 3.12+ |
| RAM | 4 GB | 8 GB+ |
| Disk | 500 MB (uygulama) + Video alanı | 2 GB+ boş alan |
| FFmpeg | 4.x | 6.x+ |

---

## Windows Kurulumu

### 1️⃣ Python Kurulumu

1. [python.org](https://www.python.org/downloads/) sayfasına gidin
2. **Python 3.12+** indirin
3. Kurulum sırasında **"Add Python to PATH"** kutusunu işaretleyin
4. Doğrulayın:
   ```powershell
   python --version
   ```

### 2️⃣ FFmpeg Kurulumu

#### Otomatik (Önerilen)

PowerShell'i **Yönetici** olarak açın:

```powershell
# Tek satırlık kurulum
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
Write-Host "✅ FFmpeg kuruldu!"
```

#### Manuel

1. [FFmpeg Builds](https://github.com/BtbN/FFmpeg-Builds/releases) sayfasına gidin
2. `ffmpeg-master-latest-win64-gpl.zip` indirin
3. `C:\ffmpeg` klasörüne çıkartın
4. **Sistem Path**'ine `C:\ffmpeg\bin` ekleyin:
   - Başlat → "Ortam değişkenleri" ara
   - "Sistem ortam değişkenlerini düzenle"
   - "Path" → "Düzenle" → "Yeni" → `C:\ffmpeg\bin`
5. Komut istemini yeniden açın

### 3️⃣ Projeyi İndirin

```powershell
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter
```

### 4️⃣ Bağımlılıkları Yükleyin

```powershell
pip install -r requirements.txt
```

---

## macOS Kurulumu

### 1️⃣ Homebrew (Yoksa)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2️⃣ Python ve FFmpeg

```bash
brew install python@3.12 ffmpeg
```

### 3️⃣ Projeyi İndirin

```bash
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter
pip3 install -r requirements.txt
```

---

## Linux Kurulumu

### Ubuntu / Debian

```bash
# Python ve FFmpeg
sudo apt update
sudo apt install python3 python3-pip python3-tk ffmpeg -y

# Projeyi indir
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter
pip3 install -r requirements.txt
```

### Fedora / RHEL

```bash
sudo dnf install python3 python3-pip python3-tkinter ffmpeg -y
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter
pip3 install -r requirements.txt
```

### Arch Linux

```bash
sudo pacman -S python python-pip tk ffmpeg
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter
pip install -r requirements.txt
```

---

## Doğrulama

Kurulumun başarılı olduğunu kontrol edin:

```bash
# Python sürümü
python --version       # 3.10+ olmalı

# FFmpeg sürümü
ffmpeg -version        # 4.x+ olmalı

# Pillow kütüphanesi
python -c "import PIL; print(PIL.__version__)"
```

Hepsi sorunsuzsa uygulamayı başlatın:

```bash
python video_converter_gui.py
```

---

## Sorun Giderme

### `'python' tanınmadı`
- **Windows**: Python kurulumunda "Add Python to PATH"i işaretlemeyi unuttunuz. Yeniden kurun.
- **Linux/macOS**: `python3` kullanın (`python` yerine)

### `'ffmpeg' tanınmadı`
- FFmpeg Path'e ekli değil
- Komut istemini yeniden başlatın
- Yukarıdaki manuel adımları izleyin

### `ModuleNotFoundError: No module named 'PIL'`
```bash
pip install Pillow
```

### `ModuleNotFoundError: No module named 'tkinter'`
- **Windows**: Python'u "tcl/tk and IDLE" özelliği ile yeniden kurun
- **Linux**: `sudo apt install python3-tk`
- **macOS**: `brew install python-tk`

### `ttk.Progressbar Layout hatası`
- Python sürümünüz çok eski. 3.10+ gerekli.

---

## ✅ Sonraki Adımlar

Kurulum tamamlandıysa, [README.md](../README.md) dosyasındaki kullanım örneklerine göz atın.

İhtiyaç duyduğunuzda [Issues](https://github.com/1000inci/universal-video-converter/issues) sekmesinden bize ulaşabilirsiniz.
