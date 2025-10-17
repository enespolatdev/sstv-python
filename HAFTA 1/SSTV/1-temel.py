# SSTV - Kod 5
# Basit SSTV mantığı: Resimdeki parlaklık -> ses frekansına çevrilir ve WAV dosyası üretilir
from PIL import Image
import wave, struct, math

# 1x5 piksellik örnek gri tonlama resmi (manuel oluşturulmuş)
pixels = [0, 64, 128, 192, 255]  # siyah → beyaz arası 5 parlaklık değeri
sample_rate = 44100
duration_per_pixel = 0.1  # saniye

wav_file = wave.open("basit_sstv.wav", "w")
wav_file.setnchannels(1)
wav_file.setsampwidth(2)
wav_file.setframerate(sample_rate)

for p in pixels:
    # 1500-2300 Hz arası frekans
    freq = 1500 + (p / 255) * 800
    for i in range(int(sample_rate * duration_per_pixel)):
        value = int(32767.0 * math.sin(2.0 * math.pi * freq * (i / sample_rate)))
        wav_file.writeframes(struct.pack('<h', value))

wav_file.close()
print("basit_sstv.wav üretildi ✅")

