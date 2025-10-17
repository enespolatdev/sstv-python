# pyinstaller --onefile --windowed bmp_donusturucu_gui.py
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os

def dosya_sec():
    """Kullanıcıya JPG dosyası seçtirir ve etikete yollar."""
    dosya_yolu = filedialog.askopenfilename(
        title="JPG Dosyası Seç",
        filetypes=[("JPEG Dosyaları", "*.jpg;*.jpeg"), ("Tüm Dosyalar", "*.*")]
    )
    if dosya_yolu:
        secilen_dosya.set(dosya_yolu)

def donustur():
    """Seçilen JPG dosyasını 320x256 24-bit BMP formatına dönüştürür."""
    yol = secilen_dosya.get()
    if not yol:
        messagebox.showwarning("Uyarı", "Lütfen bir JPG dosyası seçin.")
        return

    try:
        # Görüntüyü aç
        img = Image.open(yol)

        # RGB moduna çevir
        img = img.convert("RGB")

        # Yeniden boyutlandır
        img = img.resize((320, 256), Image.LANCZOS)

        # Kaydedilecek dosya yolu
        klasor, dosya = os.path.split(yol)
        isim, _ = os.path.splitext(dosya)
        cikis_yolu = os.path.join(klasor, f"{isim}_converted.bmp")

        # BMP olarak kaydet
        img.save(cikis_yolu, format="BMP")

        messagebox.showinfo("Başarılı ✅", f"Dönüştürme tamamlandı!\n\nKaydedilen dosya:\n{cikis_yolu}")

    except Exception as e:
        messagebox.showerror("Hata ❌", f"Dönüştürme sırasında bir hata oluştu:\n{e}")

# -------------------- GUI --------------------

pencere = tk.Tk()
pencere.title("JPG → BMP Dönüştürücü")
pencere.geometry("450x180")
pencere.resizable(False, False)

secilen_dosya = tk.StringVar()

# Başlık
baslik = tk.Label(pencere, text="📸 JPG → 🟦 320x256 24-bit BMP Dönüştürücü", font=("Arial", 12, "bold"))
baslik.pack(pady=10)

# Dosya seçme çerçevesi
cerceve = tk.Frame(pencere)
cerceve.pack(pady=5)

girdi = tk.Entry(cerceve, textvariable=secilen_dosya, width=40)
girdi.pack(side=tk.LEFT, padx=5)

btn_sec = tk.Button(cerceve, text="Dosya Seç", command=dosya_sec)
btn_sec.pack(side=tk.LEFT, padx=5)

# Dönüştürme butonu
btn_donustur = tk.Button(pencere, text="Dönüştür", command=donustur, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=15)
btn_donustur.pack(pady=15)

# Çıkış butonu
btn_cikis = tk.Button(pencere, text="Çıkış", command=pencere.quit, bg="#d9534f", fg="white", width=10)
btn_cikis.pack()

pencere.mainloop()
