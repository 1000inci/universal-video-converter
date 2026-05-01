@echo off
REM ============================================
REM Universal Video Converter - Batch Örnek
REM Windows için toplu dönüştürme örnegi
REM ============================================

echo.
echo ============================================
echo  Universal Video Converter - Batch Mode
echo ============================================
echo.

REM Klasördeki tüm MP4'leri LG TV için dönüştür
echo [1/3] LG TV formatına dönüştürülüyor...
python ..\universal_converter.py "C:\Users\%USERNAME%\Videos" --profile lg_tv --quality normal

echo.

REM Aynı dosyaları iPhone için de dönüştür
echo [2/3] iPhone formatına dönüştürülüyor...
python ..\universal_converter.py "C:\Users\%USERNAME%\Videos" --profile iphone --quality fast

echo.

REM YouTube için yüksek kalite hazırla
echo [3/3] YouTube hazırlığı...
python ..\universal_converter.py "C:\Users\%USERNAME%\Videos" --profile youtube --quality high

echo.
echo ============================================
echo  Tüm dönüştürmeler tamamlandı!
echo ============================================
echo.
pause
