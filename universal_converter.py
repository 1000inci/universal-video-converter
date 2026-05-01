#!/usr/bin/env python3
"""
Universal Video Converter - Tüm Cihazlara Dönüştürme
=====================================================
MP4, MKV, AVI, MOV ve diğer formatları şu cihazlara dönüştürür:
- LG, Samsung, Sony, Philips Smart TV
- iPhone, iPad, Android
- YouTube, Vimeo hazırlık
- DVD, Blu-ray
- Web Streaming (WebM)

Kullanım:
  python universal_converter.py <dosya_veya_klasör> [--profile <profil>] [--quality <kalite>]
  
Profiller:
  lg_tv, samsung_tv, sony_tv, apple_tv, iphone, android, youtube, dvd, webm, all
  
Kalite:
  fast (hızlı), normal (orta), high (yüksek)

Örnekler:
  python universal_converter.py video.mp4 --profile lg_tv --quality normal
  python universal_converter.py ./Videolar --profile all --quality high
  python universal_converter.py video.mp4 (tüm formatlara dönüştürür)
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime
import json
import argparse

try:
    import ffmpeg
except ImportError:
    print("❌ ffmpeg-python yüklü değil.")
    print("   Kurulum: py -3.14 -m pip install ffmpeg-python")
    sys.exit(1)


# Dönüştürme Profilleri
PROFILES = {
    "lg_tv": {
        "name": "LG Smart TV",
        "extension": ".mp4",
        "vcodec": "libx264",
        "acodec": "aac",
        "video_settings": {"crf": 23, "preset": "medium"},
        "audio_settings": {"bitrate": "128k", "channels": 2, "sample_rate": 48000},
        "resolution": 1920,
        "fps": 30,
        "info": "H.264 + AAC, Full HD"
    },
    
    "samsung_tv": {
        "name": "Samsung Smart TV",
        "extension": ".mp4",
        "vcodec": "libx264",
        "acodec": "aac",
        "video_settings": {"crf": 23, "preset": "medium"},
        "audio_settings": {"bitrate": "192k", "channels": 2, "sample_rate": 48000},
        "resolution": 1920,
        "fps": 30,
        "info": "H.264 + AAC, Full HD"
    },
    
    "sony_tv": {
        "name": "Sony Smart TV (Bravia)",
        "extension": ".mp4",
        "vcodec": "libx265",  # H.265 desteği
        "acodec": "aac",
        "video_settings": {"crf": 23, "preset": "medium"},
        "audio_settings": {"bitrate": "192k", "channels": 2, "sample_rate": 48000},
        "resolution": 3840,  # 4K destek
        "fps": 60,
        "info": "H.265 + AAC, 4K"
    },
    
    "apple_tv": {
        "name": "Apple TV / macOS",
        "extension": ".mp4",
        "vcodec": "libx264",
        "acodec": "aac",
        "video_settings": {"crf": 23, "preset": "medium", "profile": "high"},
        "audio_settings": {"bitrate": "256k", "channels": 2, "sample_rate": 48000},
        "resolution": 1920,
        "fps": 30,
        "info": "H.264 + AAC, Apple uyumlu"
    },
    
    "iphone": {
        "name": "iPhone / iPad",
        "extension": ".mp4",
        "vcodec": "libx264",
        "acodec": "aac",
        "video_settings": {"crf": 28, "preset": "fast"},  # Hızlı encode
        "audio_settings": {"bitrate": "128k", "channels": 2, "sample_rate": 48000},
        "resolution": 1280,  # Optimize edilmiş
        "fps": 30,
        "info": "Optimize iOS, 720p"
    },
    
    "android": {
        "name": "Android Telefon/Tablet",
        "extension": ".mp4",
        "vcodec": "libx264",
        "acodec": "aac",
        "video_settings": {"crf": 28, "preset": "fast"},
        "audio_settings": {"bitrate": "128k", "channels": 2, "sample_rate": 44100},
        "resolution": 1280,
        "fps": 30,
        "info": "Optimize Android, 720p"
    },
    
    "youtube": {
        "name": "YouTube / Vimeo Hazırlık",
        "extension": ".mp4",
        "vcodec": "libx264",
        "acodec": "aac",
        "video_settings": {"crf": 18, "preset": "slow"},  # Yüksek kalite
        "audio_settings": {"bitrate": "320k", "channels": 2, "sample_rate": 48000},
        "resolution": 3840,  # 4K destek
        "fps": 60,
        "info": "Yüksek kalite, 4K 60fps"
    },
    
    "dvd": {
        "name": "DVD (MPEG-2)",
        "extension": ".mpeg",
        "vcodec": "mpeg2video",
        "acodec": "libmp3lame",
        "video_settings": {"q": 5},
        "audio_settings": {"bitrate": "192k", "channels": 2},
        "resolution": 720,
        "fps": 29.97,
        "info": "MPEG-2 + MP3, DVD standart"
    },
    
    "webm": {
        "name": "WebM (Web Streaming)",
        "extension": ".webm",
        "vcodec": "libvpx-vp9",
        "acodec": "libopus",
        "video_settings": {"crf": 30, "preset": "slow"},
        "audio_settings": {"bitrate": "128k", "channels": 2},
        "resolution": 1920,
        "fps": 30,
        "info": "VP9 + Opus, Web uyumlu"
    }
}

# Kalite Seçenekleri
QUALITY_SETTINGS = {
    "fast": {
        "preset": "ultrafast",
        "crf_offset": 6,  # CRF'ye ekle (daha düşük kalite)
        "description": "⚡ Hızlı (düşük kalite)"
    },
    "normal": {
        "preset": "medium",
        "crf_offset": 0,
        "description": "⏱️  Normal (orta kalite)"
    },
    "high": {
        "preset": "slow",
        "crf_offset": -3,  # CRF'den çıkar (daha yüksek kalite)
        "description": "🎬 Yüksek (kaliteli)"
    }
}


def check_ffmpeg():
    """FFmpeg'in yüklü olduğunu kontrol et."""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5, check=True)
        return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        print("❌ FFmpeg sisteminizde yüklü değil.")
        print("   Kurulum: py -3.14 -m pip install ffmpeg-python")
        return False


def get_video_info(input_file):
    """Video dosyasının bilgilerini al."""
    try:
        probe = ffmpeg.probe(input_file)
        video_stream = next(
            (s for s in probe["streams"] if s["codec_type"] == "video"), None
        )
        audio_stream = next(
            (s for s in probe["streams"] if s["codec_type"] == "audio"), None
        )

        duration = float(probe["format"].get("duration", 0))
        
        info = {
            "duration": duration,
            "duration_formatted": f"{int(duration // 60)}:{int(duration % 60):02d}",
            "video_codec": video_stream.get("codec_name", "unknown") if video_stream else None,
            "width": video_stream.get("width") if video_stream else 0,
            "height": video_stream.get("height") if video_stream else 0,
            "fps": float(eval(video_stream["r_frame_rate"])) if video_stream and "r_frame_rate" in video_stream else 0,
            "audio_codec": audio_stream.get("codec_name", "unknown") if audio_stream else None,
            "audio_channels": audio_stream.get("channels", 0) if audio_stream else 0,
        }
        return info
    except Exception as e:
        print(f"⚠️  Video bilgisi alınamadı: {e}")
        return None


def convert_video(input_file, output_file, profile, quality="normal"):
    """
    Video dosyasını belirlenen profile göre dönüştür.
    """
    if not os.path.exists(input_file):
        print(f"❌ Dosya bulunamadı: {input_file}")
        return False

    profile_config = PROFILES[profile]
    quality_config = QUALITY_SETTINGS[quality]
    
    print(f"\n{'='*60}")
    print(f"📹 {profile_config['name']}")
    print(f"{'='*60}")
    print(f"📥 Giriş: {os.path.basename(input_file)}")
    print(f"📤 Çıktı: {os.path.basename(output_file)}")
    print(f"⚙️  Kalite: {quality_config['description']}")
    print(f"📊 Bilgi: {profile_config['info']}")

    # Video bilgilerini al
    info = get_video_info(input_file)
    if info:
        print(f"\n📋 Dosya Bilgileri:")
        print(f"   Çözünürlük: {info['width']}x{info['height']} @ {info['fps']:.1f}fps")
        print(f"   Ses: {info['audio_codec']} - {info['audio_channels']} kanal")
        print(f"   Süre: {info['duration_formatted']}")

    try:
        print(f"\n⏳ Dönüştürme başladı...\n")

        stream = ffmpeg.input(input_file)

        # Video stream
        video = stream["v"]
        
        # Çözünürlük ayarla
        if profile != "dvd":
            video = video.filter("scale", w=profile_config["resolution"], h=-1)
        else:
            # DVD için NTSC standart
            video = video.filter("scale", w=720, h=480)
        
        # FPS ayarla
        video = video.filter("fps", fps=profile_config["fps"])

        # Audio stream
        audio = stream["a"]
        audio = audio.filter("aformat", sample_rates=profile_config["audio_settings"]["sample_rate"])

        # Output ayarları hazırla
        output_kwargs = {
            "vcodec": profile_config["vcodec"],
            "acodec": profile_config["acodec"],
            "ac": profile_config["audio_settings"]["channels"],
        }

        # Video ayarları
        if "crf" in profile_config["video_settings"]:
            crf = profile_config["video_settings"]["crf"] + quality_config["crf_offset"]
            output_kwargs["crf"] = max(0, min(51, crf))  # CRF aralığı: 0-51
            output_kwargs["preset"] = quality_config["preset"]

        # Audio ayarları
        if "bitrate" in profile_config["audio_settings"]:
            output_kwargs["audio_bitrate"] = profile_config["audio_settings"]["bitrate"]

        # Profil özel ayarlar
        if "profile" in profile_config["video_settings"]:
            output_kwargs["profile"] = profile_config["video_settings"]["profile"]

        # Output
        output = ffmpeg.output(video, audio, output_file, **output_kwargs)

        # Mevcut dosyayı kontrol et
        if os.path.exists(output_file):
            print(f"⚠️  Dosya zaten var: {os.path.basename(output_file)}")
            output = output.overwrite_output()

        # Dönüştürme başlat
        ffmpeg.run(output, quiet=False, overwrite_output=True)

        # Sonuç
        if os.path.exists(output_file):
            file_size_mb = os.path.getsize(output_file) / (1024 * 1024)
            print(f"\n✅ {profile_config['name']} - Başarılı!")
            print(f"   Dosya: {os.path.basename(output_file)}")
            print(f"   Boyut: {file_size_mb:.1f} MB")
            return True
        else:
            print(f"\n❌ Dosya oluşturulamadı")
            return False

    except ffmpeg.Error as e:
        print(f"\n❌ Hata: {e.stderr.decode() if e.stderr else str(e)}")
        return False
    except Exception as e:
        print(f"\n❌ Hata: {e}")
        return False


def batch_convert(input_path, profiles=None, quality="normal"):
    """
    Dosya veya klasördeki dosyaları dönüştür.
    """
    if profiles is None:
        profiles = list(PROFILES.keys())
    
    if profiles == ["all"]:
        profiles = list(PROFILES.keys())

    # Dosyaları bul
    if os.path.isfile(input_path):
        files = [input_path]
    elif os.path.isdir(input_path):
        files = list(Path(input_path).glob("*.[mM][pP]4"))
        files += list(Path(input_path).glob("*.[mM][kK][vV]"))
        files += list(Path(input_path).glob("*.[aA][vV][iI]"))
        files += list(Path(input_path).glob("*.[mM][oO][vV]"))
    else:
        print(f"❌ Dosya veya klasör bulunamadı: {input_path}")
        return

    if not files:
        print(f"❌ Video dosyası bulunamadı")
        return

    print(f"\n📁 Bulunan {len(files)} video dosyası")
    for i, f in enumerate(files, 1):
        print(f"   {i}. {os.path.basename(f)}")

    # Dönüştürme profillerini göster
    print(f"\n🎯 Dönüştürülecek Formatlar ({len(profiles)}):")
    for p in profiles:
        if p in PROFILES:
            print(f"   • {PROFILES[p]['name']}")

    response = input(f"\nDevam etsin mi? (y/n): ").lower()
    if response != "y":
        print("❌ İptal edildi")
        return

    # Dönüştürme yap
    start_time = datetime.now()
    total_files = len(files) * len(profiles)
    processed = 0

    for file_path in files:
        name, ext = os.path.splitext(file_path)
        
        for profile in profiles:
            if profile not in PROFILES:
                continue
            
            processed += 1
            print(f"\n[{processed}/{total_files}]", end="")
            
            output_ext = PROFILES[profile]["extension"]
            output_file = f"{name}_{profile}{output_ext}"
            
            convert_video(file_path, output_file, profile, quality)

    # Özet
    elapsed = datetime.now() - start_time
    print(f"\n{'='*60}")
    print(f"✅ Tüm dönüştürmeler tamamlandı!")
    print(f"   Toplam süre: {elapsed}")
    print(f"   Dosya sayısı: {len(files)}")
    print(f"   Format sayısı: {len(profiles)}")
    print(f"{'='*60}\n")


def main():
    """Ana program."""
    if not check_ffmpeg():
        sys.exit(1)

    parser = argparse.ArgumentParser(
        description="Tüm Cihazlara Video Dönüştürücü",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Örnekler:
  py -3.14 universal_converter.py video.mp4
  py -3.14 universal_converter.py video.mp4 --profile lg_tv --quality high
  py -3.14 universal_converter.py ./Videolar --profile samsung_tv iphone
  py -3.14 universal_converter.py ./Videolar --quality fast

Profiller:
  lg_tv, samsung_tv, sony_tv, apple_tv, iphone, android, youtube, dvd, webm

Kalite:
  fast (⚡ hızlı), normal (⏱️  orta), high (🎬 yüksek)
        """
    )

    parser.add_argument("input", help="Dosya veya klasör yolu")
    parser.add_argument(
        "--profile", "-p",
        nargs="+",
        default=["all"],
        help="Dönüştürme profili (varsayılan: all)"
    )
    parser.add_argument(
        "--quality", "-q",
        choices=["fast", "normal", "high"],
        default="normal",
        help="Dönüştürme kalitesi (varsayılan: normal)"
    )

    args = parser.parse_args()

    print("\n" + "="*60)
    print("🎬 UNIVERSAL VIDEO CONVERTER")
    print("="*60 + "\n")

    batch_convert(args.input, args.profile, args.quality)


if __name__ == "__main__":
    main()
