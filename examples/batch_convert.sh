#!/bin/bash
# ============================================
# Universal Video Converter - Batch Örnek
# Linux/macOS için toplu dönüştürme
# ============================================

echo ""
echo "============================================"
echo " Universal Video Converter - Batch Mode"
echo "============================================"
echo ""

VIDEO_DIR="$HOME/Videos"

# Klasördeki tüm MP4'leri LG TV için dönüştür
echo "[1/3] LG TV formatına dönüştürülüyor..."
python3 ../universal_converter.py "$VIDEO_DIR" --profile lg_tv --quality normal

echo ""

# Aynı dosyaları iPhone için de dönüştür
echo "[2/3] iPhone formatına dönüştürülüyor..."
python3 ../universal_converter.py "$VIDEO_DIR" --profile iphone --quality fast

echo ""

# YouTube için yüksek kalite hazırla
echo "[3/3] YouTube hazırlığı..."
python3 ../universal_converter.py "$VIDEO_DIR" --profile youtube --quality high

echo ""
echo "============================================"
echo " Tüm dönüştürmeler tamamlandı!"
echo "============================================"
echo ""
