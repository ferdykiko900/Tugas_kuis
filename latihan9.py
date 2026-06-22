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

    # Kunci jawaban Soal 9 adalah A (48)
    if jawaban == "A":
        messagebox.showinfo("Benar", "Jawaban Anda benar! Hasilnya adalah 48")
    else:
        messagebox.showerror("Salah", "Jawaban Anda salah. Coba hitung lagi ya!")


def soal_selanjutnya():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Mengarah ke file kuis soal berikutnya
    target = os.path.join(script_dir, "latihan10.py")
    if os.path.exists(target):
        root.withdraw()
        subprocess.Popen([sys.executable, target], cwd=script_dir)
    else:
        messagebox.showerror("Error", "File latihan.py tidak ditemukan.")


# Membuat window utama (Ukuran disesuaikan agar pas dengan gambar landscape)
root = tk.Tk()
root.title("Kuis Matematika")
root.geometry("550x650")
root.resizable(False, False)

# Frame utama
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Judul
title = tk.Label(main_frame, text="KUIS MATEMATIKA", font=("Arial", 16, "bold"))
title.pack(pady=(0, 15))

# Frame gambar (Ukurannya disesuaikan dengan proporsi gambar soal matematika)
frame_gambar = tk.Frame(main_frame, bg="#E0E0E0", relief="solid", borderwidth=1, width=480, height=270)
frame_gambar.pack(pady=(0, 15))
frame_gambar.pack_propagate(False)

# Coba load gambar soal matematika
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
question = tk.Label(main_frame, text="Berapakah hasil dari soal di atas?", font=("Arial", 13, "bold"))
question.pack(pady=(0, 10))

# Variable untuk jawaban
jawaban_var = tk.StringVar()

# Frame opsi jawaban
frame_opsi = tk.Frame(main_frame)
frame_opsi.pack(fill="x", pady=(5, 15))

# Opsi jawaban disesuaikan dengan hasil matematika
options = [
    ("A. 48", "A"),
    ("B. 34", "B"),
    ("C. 40", "C"),
    ("D. 44", "D"),
]

for text, value in options:
    rb = tk.Radiobutton(
        frame_opsi,
        text=text,
        variable=jawaban_var,
        value=value,
        font=("Arial", 11),
        anchor="w"
    )
    rb.pack(fill="x", pady=4)

# Frame tombol
btn_frame = tk.Frame(main_frame)
btn_frame.pack(fill="x", pady=(10, 0))

btn_check = tk.Button(btn_frame, text="Cek Jawaban", bg="green", fg="white", font=("Arial", 11, "bold"), command=cek_jawaban, padx=10, pady=5)
btn_check.pack(side="left", padx=(0, 10))

btn_next = tk.Button(btn_frame, text="Soal Selanjutnya", bg="blue", fg="white", font=("Arial", 11, "bold"), command=soal_selanjutnya, padx=10, pady=5)
btn_next.pack(side="left")

root.mainloop()