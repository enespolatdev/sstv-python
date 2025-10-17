from PIL import Image

# python image_bitmap.py


# Giriş ve çıkış dosya yolları
input_file = "resim.jpg"       # Dönüştürmek istediğin JPG dosyası
output_file = "resim.bmp"     # Kaydedilecek BMP dosyası

# 1️⃣ Görüntüyü aç
img = Image.open(input_file)

# 2️⃣ RGB moduna çevir (24-bit BMP için gerekli)
img = img.convert("RGB")

# 3️⃣ 320x256 boyutuna yeniden boyutlandır
img = img.resize((320, 256), Image.LANCZOS)

# 4️⃣ BMP formatında kaydet
img.save(output_file, format="BMP")

print(f"✅ Dönüştürme tamamlandı: {output_file}")
