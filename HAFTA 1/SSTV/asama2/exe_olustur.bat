@echo off
REM =======================================================
REM  BMP Dönüştürücü GUI için EXE oluşturma scripti
REM  Python 3.13 + PyInstaller kullanır
REM =======================================================

echo.
echo 🧰 EXE Dosyasi Olusturma Basliyor...
echo.

REM Python 3.13 ile PyInstaller calistiriliyor
py -3.13 -m PyInstaller --onefile --windowed bmp_donusturucu_gui.py

echo.
echo ✅ Islem tamamlandi!
echo 📁 Olusan dosya: dist\bmp_donusturucu_gui.exe
echo.

pause
