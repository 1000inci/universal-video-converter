# 🤝 Katkıda Bulunma Rehberi

Universal Video Converter'a katkıda bulunmak istediğiniz için teşekkürler! Bu rehber, projeye nasıl katkıda bulunabileceğinizi açıklar.

## 📋 İçindekiler

- [Davranış Kuralları](#davranış-kuralları)
- [Nasıl Katkı Sağlayabilirim?](#nasıl-katkı-sağlayabilirim)
- [Geliştirme Süreci](#geliştirme-süreci)
- [Stil Rehberi](#stil-rehberi)
- [Pull Request Süreci](#pull-request-süreci)

---

## Davranış Kuralları

Bu projede herkesin saygılı, yapıcı ve profesyonel bir tutum sergilemesini bekliyoruz. Tüm katılımcılara karşı:

- ✅ Saygılı olun
- ✅ Yapıcı geri bildirim verin
- ✅ Farklı görüşlere açık olun
- ✅ Empati gösterin
- ❌ Kişisel saldırılardan kaçının
- ❌ Trolling, hakaret veya rahatsız edici davranışlar yasaktır

---

## Nasıl Katkı Sağlayabilirim?

### 🐛 Hata Bildirme

Bir bug bulduğunuzda [Issue](https://github.com/1000inci/universal-video-converter/issues/new) açın:

**Hata raporunuzda olması gerekenler:**
- Net ve açıklayıcı bir başlık
- Hatayı tekrar üretme adımları
- Beklenen ve gerçekleşen davranış
- Ekran görüntüleri / hata logları
- Sistem bilgileri (OS, Python sürümü, FFmpeg sürümü)

**Örnek format:**
```markdown
**Açıklama**: Dönüştürme sırasında uygulama donuyor

**Adımlar**:
1. Bir 4K MP4 dosyası ekledim
2. Sony TV profilini seçtim
3. "Dönüştür"e tıkladım
4. %30'a geldikten sonra donuyor

**Beklenen**: Dönüştürmenin tamamlanması
**Gerçekleşen**: Uygulamanın yanıt vermemesi

**Sistem**:
- OS: Windows 11
- Python: 3.12.1
- FFmpeg: 6.1
```

### 💡 Özellik Önerme

Yeni bir özellik öneriyorsanız:
1. Önce mevcut [Issues](https://github.com/1000inci/universal-video-converter/issues)'da arayın
2. Yeni bir Issue açın ve **"enhancement"** etiketi ekleyin
3. Kullanım senaryosunu ve faydasını açıklayın

### 📝 Dokümantasyon

Dokümantasyonun iyileştirilmesi her zaman değerlidir:
- Yazım hataları
- Daha iyi açıklamalar
- Yeni dil çevirileri
- Örnekler ve eğitim videoları

### 💻 Kod Katkısı

Aşağıdaki adımları izleyin:

1. Repoyu **fork**'layın
2. Yerel makinenize klonlayın:
   ```bash
   git clone https://github.com/SIZIN_KULLANICI/universal-video-converter.git
   ```
3. Yeni bir branch oluşturun:
   ```bash
   git checkout -b feature/harika-yeni-ozellik
   ```
4. Değişikliklerinizi yapın ve test edin
5. Commit edin ve push'layın
6. Pull Request açın

---

## Geliştirme Süreci

### Geliştirme Ortamı Kurma

```bash
# Repoyu klonla
git clone https://github.com/1000inci/universal-video-converter.git
cd universal-video-converter

# Sanal ortam oluştur
python -m venv venv

# Aktif et
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

### Test Etme

```bash
# GUI'yi test et
python video_converter_gui.py

# CLI'yi test et
python universal_converter.py test_video.mp4 --profile lg_tv
```

---

## Stil Rehberi

### Python Kod Stili

[PEP 8](https://www.python.org/dev/peps/pep-0008/) standardına uyun:

```python
# ✅ İYİ
def convert_video(input_file: str, profile: str) -> bool:
    """
    Videoyu belirli profile dönüştürür.
    
    Args:
        input_file: Giriş dosyası yolu
        profile: Hedef profil adı
    
    Returns:
        Başarılı olup olmadığı
    """
    if not os.path.exists(input_file):
        return False
    # ...

# ❌ KÖTÜ
def convert(f,p):
    if not os.path.exists(f):return False
```

### Commit Mesajları

[Conventional Commits](https://www.conventionalcommits.org/) formatını kullanın:

- `feat:` Yeni özellik
- `fix:` Hata düzeltmesi
- `docs:` Dokümantasyon değişikliği
- `style:` Kod stili (mantık etkilemez)
- `refactor:` Refactoring
- `test:` Test ekleme/düzeltme
- `chore:` Yapılandırma/bakım

**Örnekler:**
```
feat: Sony TV için 4K profil eklendi
fix: İptal butonunda thread güvenliği düzeltildi
docs: README'ye macOS kurulum bölümü eklendi
```

### Kod Düzeni

```python
# 1. Standart kütüphaneler
import os
import sys

# 2. Üçüncü taraf kütüphaneler
from PIL import Image
import ffmpeg

# 3. Yerel modüller
from .utils import format_seconds
```

---

## Pull Request Süreci

### Önce Kontrol Edin

- [ ] Kod PEP 8 ile uyumlu mu?
- [ ] Yeni özellik test edildi mi?
- [ ] Dokümantasyon güncellendi mi?
- [ ] CHANGELOG.md güncellendi mi?
- [ ] Commit mesajları açıklayıcı mı?

### PR Şablonu

```markdown
## Açıklama
Bu PR ne yapıyor?

## Tür
- [ ] 🐛 Bug fix
- [ ] ✨ Yeni özellik
- [ ] 📝 Dokümantasyon
- [ ] 🎨 Stil değişikliği
- [ ] ♻️ Refactor

## Test Edildi mi?
- [ ] Windows
- [ ] macOS
- [ ] Linux

## Ekran Görüntüleri (varsa)
...

## İlgili Issue
Closes #123
```

### İnceleme Süreci

1. PR'ınız açılınca otomatik kontroller çalışır
2. Maintainer'lar kodu inceler
3. Geri bildirimleri uygularsınız
4. Onay sonrası merge edilir

---

## 🎉 Teşekkürler!

Her katkı, ne kadar küçük olursa olsun değerlidir. Topluluğumuza katıldığınız için teşekkürler!

Sorularınız mı var? [Discussions](https://github.com/1000inci/universal-video-converter/discussions) bölümünde sorabilirsiniz.
