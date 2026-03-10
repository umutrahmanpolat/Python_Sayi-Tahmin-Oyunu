import tkinter as tk
from tkinter import messagebox
import random

class SayiTahminApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sayı Tahmin Oyunu")
        self.root.geometry("300x250")
        
        self.tutulan_sayi = random.randint(1, 100)
        self.deneme_sayisi = 0
        
        self.label = tk.Label(root, text="1-100 arası bir sayı tuttum!", pady=10)
        self.label.pack()

        self.tahmin_entry = tk.Entry(root)
        self.tahmin_entry.pack(pady=5)

        self.kontrol_butonu = tk.Button(root, text="Tahmin Et", command=self.tahmin_kontrol)
        self.kontrol_butonu.pack(pady=10)

        self.sonuc_label = tk.Label(root, text="", fg="blue")
        self.sonuc_label.pack(pady=5)

    def tahmin_kontrol(self):
        try:
            tahmin = int(self.tahmin_entry.get())
            self.deneme_sayisi += 1
            
            if tahmin < self.tutulan_sayi:
                self.sonuc_label.config(text="Daha BÜYÜK bir sayı! 🔼", fg="orange")
            elif tahmin > self.tutulan_sayi:
                self.sonuc_label.config(text="Daha KÜÇÜK bir sayı! 🔽", fg="red")
            else:
                messagebox.showinfo("Tebrikler!", f"{self.deneme_sayisi}. denemede bildin!")
                self.yeniden_baslat()
        except ValueError:
            messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin!")
        
        self.tahmin_entry.delete(0, tk.END)

    def yeniden_baslat(self):
        self.tutulan_sayi = random.randint(1, 100)
        self.deneme_sayisi = 0
        self.sonuc_label.config(text="Yeni oyun başladı!", fg="green")

if __name__ == "__main__":
    root = tk.Tk()
    app = SayiTahminApp(root)
    root.mainloop()