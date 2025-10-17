# Tkinter - Kod 3
import tkinter as tk

pencere = tk.Tk()
pencere.title("Amatör Telsiz Arayüzü")
pencere.geometry("300x200")

etiket = tk.Label(pencere, text="Merhaba, Tkinter!")
etiket.pack(pady=20)

pencere.mainloop()
