import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox


def cek_jawaban():
    jawaban = jawaban_var.get()
    if not jawaban:
        messagebox.showwarning("Peringatan", "Silakan pilih salah satu jawaban!")
        return

    # Jawaban yang benar sekarang adalah "d" (Baju Bodo - Pakaian Adat Sulawesi Selatan)
    if jawaban == "d":
        messagebox.showinfo("Benar", "Jawaban Anda benar! Gambar tersebut adalah BAJU BODO, pakaian adat tradisional dari Sulawesi Selatan (Suku Bugis/Makassar) yang dikenal sebagai salah satu busana tertua di dunia.")
    else:
        messagebox.showerror("Salah", "Jawaban Anda salah. Jawaban yang benar adalah D. Baju Bodo.")


def kembali_ke_beranda():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(script_dir, "beranda.py")
    if os.path.exists(target):
        root.withdraw()
        subprocess.Popen([sys.executable, target], cwd=script_dir)
    else:
        messagebox.showerror("Error", "File beranda.py tidak ditemukan.")


# Membuat window utama
root = tk.Tk()
root.title("Kuis Pakaian Adat Sulawesi")
root.geometry("500x750")
root.resizable(False, False)

# Frame utama
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Judul
title = tk.Label(main_frame, text="KUIS PAKAIAN ADAT SULAWESI", 
                 font=("Arial", 16, "bold"), fg="#8B4513")
title.pack(pady=(0, 15))

# Subtitle
subtitle = tk.Label(main_frame, text="Mengenal Pakaian Adat dari Sulawesi Selatan (Baju Bodo)", 
                    font=("Arial", 10, "italic"), fg="#666")
subtitle.pack(pady=(0, 15))

# Frame gambar
# Warna background disesuaikan dengan nuansa adat Sulawesi
frame_gambar = tk.Frame(main_frame, bg="#FFF8DC", relief="solid", 
                        borderwidth=2, width=360, height=360)
frame_gambar.pack(pady=(0, 15))
frame_gambar.pack_propagate(False)

# Coba load gambar
image_path = os.path.join(os.path.dirname(__file__), "gambar", "soal9.png")
try:
    photo = tk.PhotoImage(file=image_path)
    img_label = tk.Label(frame_gambar, image=photo, bg="#E0E0E0")
    img_label.image = photo  # Keep reference
    img_label.pack(expand=True)
except:
    placeholder = tk.Label(
        frame_gambar,
        text="[GAMBAR soal9]\n\nFile: gambar/soal9.png",
        font=("Arial", 12),
        fg="#666",
        bg="#E0E0E0"
    )
    placeholder.pack(expand=True)

# Pertanyaan
question = tk.Label(main_frame, 
                    text="Apa nama pakaian adat khas Sulawesi Selatan di atas?", 
                    font=("Arial", 13, "bold"))
question.pack(pady=(0, 10))

# Info tambahan
info = tk.Label(main_frame, 
                text="(Baju Bodo adalah busana tradisional Suku Bugis dan Makassar yang terbuat dari kain muslin tipis dan transparan, sering digunakan dalam upacara adat)", 
                font=("Arial", 9), fg="#555", wraplength=400)
info.pack(pady=(0, 10))

# Variable untuk jawaban
jawaban_var = tk.StringVar()

# Frame opsi jawaban
frame_opsi = tk.Frame(main_frame)
frame_opsi.pack(fill="x", pady=(10, 15))

# Opsi jawaban: Baju Bodo (Sulawesi) sekarang di posisi D, sisanya pakaian adat daerah lain sebagai pengecoh
options = [
    ("A. Payas Agung", "a"),     # Pakaian adat Bali
    ("B. Sadariah", "b"),        # Pakaian adat Betawi
    ("C. Ulos", "c"),            # Kain adat Sumatera Utara (Batak)
    ("D. Baju Bodo", "d"),       # Pakaian adat Sulawesi Selatan (Jawaban Benar)
]

for text, value in options:
    rb = tk.Radiobutton(
        frame_opsi,
        text=text,
        variable=jawaban_var,
        value=value,
        font=("Arial", 11),
        anchor="w",
        padx=5
    )
    rb.pack(fill="x", pady=3)

# Frame tombol
btn_frame = tk.Frame(main_frame)
btn_frame.pack(fill="x", pady=(15, 0))

btn_check = tk.Button(btn_frame, text="Cek Jawaban", 
                      command=cek_jawaban, 
                      bg="#4CAF50", fg="white", 
                      font=("Arial", 11, "bold"),
                      padx=20, pady=8)
btn_check.pack(side="left", padx=(0, 10))

btn_back = tk.Button(btn_frame, text="Kembali ke Beranda", 
                     command=kembali_ke_beranda,
                     bg="#f44336", fg="white",
                     font=("Arial", 11),
                     padx=15, pady=8)
btn_back.pack(side="left")

# Footer
footer = tk.Label(main_frame, 
                  text="🇮🇩 Mari Lestarikan Pakaian Adat Sulawesi 🇮🇩", 
                  font=("Arial", 9), fg="#8B4513")
footer.pack(pady=(20, 0))

root.mainloop()