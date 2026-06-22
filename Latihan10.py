import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox


def kembali():
    """Fungsi untuk kembali ke soal sebelumnya (Latihan10.py)"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Mengarah ke soal sebelumnya (Latihan10.py)
    target = os.path.join(script_dir, "Latihan10.py") 

    if os.path.exists(target):
        root.withdraw()
        subprocess.Popen([sys.executable, target], cwd=script_dir)
        root.destroy()
    else:
        messagebox.showerror("Error", "File Latihan10.py (soal sebelumnya) tidak ditemukan.")


def cek_jawaban():
    """Fungsi untuk memeriksa apakah jawaban yang dipilih benar"""
    jawaban = jawaban_var.get()
    if not jawaban:
        messagebox.showwarning("Warning", "Silakan pilih salah satu jawaban terlebih dahulu!")
        return

    # Perbaikan Logika: Jika gambar tersebut adalah king penguin (Opsi D)
    if jawaban == "d":
        messagebox.showinfo("Correct", "Jawaban Anda Benar! Gambar tersebut adalah king penguin.")
    else:
        # Menampilkan koreksi yang tepat sesuai kunci jawaban (king penguin)
        messagebox.showerror("Incorrect", "Jawaban Anda Salah. Jawaban yang benar adalah D.King penguin")


def soal_selanjutnya():
    """Fungsi untuk maju ke soal berikutnya (Latihan10.py)"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Mengarah ke soal berikutnya (Latihan10.py)
    target = os.path.join(script_dir, "Latihan10.py") 
    
    if os.path.exists(target):
        root.withdraw()
        subprocess.Popen([sys.executable, target], cwd=script_dir)
        root.destroy()
    else:
        messagebox.showerror("Error", "File Latihan10.py (soal berikutnya) tidak ditemukan.")


# --- INI SCRIPT UTAMA UNTUK UI ---

# Membuat window utama
root = tk.Tk()
root.title("Kuis Tebak Gambar - Soal 10")
root.geometry("500x700")
root.resizable(False, False)

# Frame utama agar tampilan rapi dengan padding
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Judul Kuis
title = tk.Label(main_frame, text="KUIS TEBAK GAMBAR", font=("Arial", 16, "bold"))
title.pack(pady=(0, 15))

# Frame kontainer untuk gambar
frame_gambar = tk.Frame(main_frame, bg="#E0E0E0", relief="solid", borderwidth=1, width=360, height=360)
frame_gambar.pack(pady=(0, 15))
frame_gambar.pack_propagate(False)

# Memuat Gambar Soal
image_path = os.path.join(os.path.dirname(__file__), "gambar", "soal10.png")

try:
    photo = tk.PhotoImage(file=image_path)
    img_label = tk.Label(frame_gambar, image=photo, bg="#E0E0E0")
    img_label.image = photo  # Menyimpan referensi gambar agar tidak terkena garbage collection
    img_label.pack(expand=True)
except Exception as e:
    # Tampilan alternatif jika file gambar "gambar/soal10.png" tidak ditemukan
    placeholder = tk.Label(
        frame_gambar,
        text=f"[ GAMBAR SOAL 10 ]\n\nPastikan file ada di:\ngambar/soal10.png",
        font=("Arial", 12),
        fg="#666",
        bg="#E0E0E0"
    )
    placeholder.pack(expand=True)

# Pertanyaan Kuis
question = tk.Label(main_frame, text="What animal is shown in the image?", font=("Arial", 14, "bold"))
question.pack(pady=(0, 10))

# Variabel tkinter untuk menyimpan pilihan Radiobutton
jawaban_var = tk.StringVar()

# Frame khusus untuk menampung pilihan Opsi Jawaban
frame_opsi = tk.Frame(main_frame)
frame_opsi.pack(fill="x", pady=(10, 15))

# Daftar pilihan (Teks yang tampil, Nilai data)
options = [
    ("A. Panda", "a"),
    ("B. Rabbit", "b"),
    ("C. Butterfly", "c"),
    ("D. King penguin", "d"),
]

# Loop untuk membuat Radiobutton secara otomatis
for text, value in options:
    rb = tk.Radiobutton(
        frame_opsi,
        text=text,
        variable=jawaban_var,
        value=value,
        font=("Arial", 11),
        anchor="w"
    )
    rb.pack(fill="x", pady=4) # Sedikit dinaikkan padding-nya agar lebih renggang dan rapi

# Frame bagian bawah untuk tombol aksi (Navigasi & Cek)
btn_frame = tk.Frame(main_frame)
btn_frame.pack(fill="x", pady=(10, 0))

# Tombol Back
btn_back = tk.Button(btn_frame, text="Back", command=kembali, width=12, bg="#d9534f", fg="white")
btn_back.pack(side="left", padx=(0, 10))

# Tombol Check Answer
btn_check = tk.Button(btn_frame, text="Check Answer", command=cek_jawaban, width=15, bg="#5cb85c", fg="white")
btn_check.pack(side="left", padx=(0, 10))

# Tombol Next Question
btn_next = tk.Button(btn_frame, text="Next Question", command=soal_selanjutnya, width=15, bg="#0275d8", fg="white")
btn_next.pack(side="left")

# Menjalankan aplikasi
root.mainloop()