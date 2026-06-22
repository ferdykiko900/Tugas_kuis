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

    # Jawaban yang benar adalah "d" (Gamelan Bali - Ansambel Musik Tradisional Bali)
    if jawaban == "d":
        messagebox.showinfo("Benar", "Jawaban Anda benar! Gambar tersebut adalah GAMELAN BALI, ansambel musik perkusi tradisional Bali yang melambangkan kebersamaan, keharmonisan, dan kesakralan.")
    else:
        messagebox.showerror("Salah", "Jawaban Anda salah. Jawaban yang benar adalah D. Gamelan Bali.")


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
root.title("Kuis Seni Musik Tradisional Bali")
root.geometry("500x750")
root.resizable(False, False)

# Frame utama
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Judul
title = tk.Label(main_frame, text="KUIS SENI MUSIK TRADISIONAL BALI", 
                 font=("Arial", 16, "bold"), fg="#8B4513")
title.pack(pady=(0, 15))

# Subtitle
subtitle = tk.Label(main_frame, text="Mengenal Gamelan Bali, Ansambel Musik Tradisional Khas Bali", 
                    font=("Arial", 10, "italic"), fg="#666")
subtitle.pack(pady=(0, 15))

# Frame gambar
# Warna background disesuaikan dengan nuansa adat Bali
frame_gambar = tk.Frame(main_frame, bg="#FFF8DC", relief="solid", 
                        borderwidth=2, width=360, height=360)
frame_gambar.pack(pady=(0, 15))
frame_gambar.pack_propagate(False)

# Coba load gambar
image_path = os.path.join(os.path.dirname(__file__), "gambar", "soal7.png")
try:
    photo = tk.PhotoImage(file=image_path)
    img_label = tk.Label(frame_gambar, image=photo, bg="#E0E0E0")
    img_label.image = photo  # Keep reference
    img_label.pack(expand=True)
except:
    placeholder = tk.Label(
        frame_gambar,
        text="[GAMBAR soal7]\n\nFile: gambar/soal7.png",
        font=("Arial", 12),
        fg="#666",
        bg="#E0E0E0"
    )
    placeholder.pack(expand=True)
# Pertanyaan
question = tk.Label(main_frame, 
                    text="Apa nama ansambel musik tradisional khas Bali yang ditunjukkan pada gambar di atas?", 
                    font=("Arial", 13, "bold"))
question.pack(pady=(0, 10))

# Info tambahan
info = tk.Label(main_frame, 
                text="(Gamelan Bali adalah ansambel musik perkusi yang dimainkan secara bersama-sama, melambangkan kebersamaan, keharmonisan, dan menjadi bagian penting dalam upacara adat serta seni pertunjukan Bali)", 
                font=("Arial", 9), fg="#555", wraplength=400)
info.pack(pady=(0, 10))

# Variable untuk jawaban
jawaban_var = tk.StringVar()

# Frame opsi jawaban
frame_opsi = tk.Frame(main_frame)
frame_opsi.pack(fill="x", pady=(10, 15))

# Opsi jawaban: Gamelan Bali (Bali) sekarang di posisi D, sisanya alat musik tradisional daerah lain sebagai pengecoh
options = [
    ("A. Angklung", "a"),        # Alat musik tradisional Jawa Barat (Sunda)
    ("B. Talempong", "b"),       # Alat musik tradisional Sumatera Barat (Minangkabau)
    ("C. Sasando", "c"),         # Alat musik tradisional Nusa Tenggara Timur (Rote)
    ("D. Gamelan Bali", "d"),    # Ansambel musik tradisional Bali (Jawaban Benar)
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
                  text="🇮🇩 Mari Lestarikan Seni Musik Tradisional Bali 🇮🇩", 
                  font=("Arial", 9), fg="#8B4513")
footer.pack(pady=(20, 0))

root.mainloop()