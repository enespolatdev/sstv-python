# Tkinter - Kod 4
import tkinter as tk

def kaydet():
    cagir = giris.get()
    cikti_label.config(text=f"Girilen Çağrı İşareti: {cagir}")

pencere = tk.Tk()
pencere.title("Çağrı İşareti Girişi")

giris = tk.Entry(pencere)
giris.pack(pady=10)

buton = tk.Button(pencere, text="Kaydet", command=kaydet)
buton.pack(pady=5)

cikti_label = tk.Label(pencere, text="")
cikti_label.pack(pady=10)

pencere.mainloop()
