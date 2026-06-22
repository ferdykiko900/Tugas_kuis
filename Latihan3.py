import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox


def kembali():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(script_dir, "Latihan2.py")  # ganti sesuai tujuan

    if os.path.exists(target):
        root.withdraw()
        subprocess.Popen([sys.executable, target], cwd=script_dir)
        root.destroy()
    else:
        messagebox.showerror("Error", "File Latihan.py not found.")


def cek_jawaban():
    jawaban = jawaban_var.get()
    if not jawaban:
        messagebox.showwarning("Warning", "Please select an answer!")
        return

    if jawaban == "d":
        messagebox.showinfo("Correct", "You are correct! The picture is of a rhinoceros.")
    else:
        messagebox.showerror("Incorrect", "Your answer is incorrect. The correct answer is D. rhinoceros.")


def soal_selanjutnya():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(script_dir, "Latihan4.py")
    if os.path.exists(target):
        root.withdraw()
        subprocess.Popen([sys.executable, target], cwd=script_dir)
    else:
        messagebox.showerror("Error", "File Latihan4.py not found.")


# Membuat window utama
root = tk.Tk()
root.title("Kuis Tebak Gambar")
root.geometry("500x700")
root.resizable(False, False)

# Frame utama
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Judul
title = tk.Label(main_frame, text="KUIS TEBAK GAMBAR", font=("Arial", 16, "bold"))
title.pack(pady=(0, 15))

# Frame gambar
frame_gambar = tk.Frame(main_frame, bg="#E0E0E0", relief="solid", borderwidth=1, width=360, height=360)
frame_gambar.pack(pady=(0, 15))
frame_gambar.pack_propagate(False)

# Coba load gambar
image_path = os.path.join(os.path.dirname(__file__), "gambar", "soal3.png")
try:
    photo = tk.PhotoImage(file=image_path)
    img_label = tk.Label(frame_gambar, image=photo, bg="#E0E0E0")
    img_label.image = photo  # Keep reference
    img_label.pack(expand=True)
except:
    placeholder = tk.Label(
        frame_gambar,
        text="[GAMBAR Soal3]\n\nFile: gambar/soal3.png",
        font=("Arial", 12),
        fg="#666",
        bg="#E0E0E0"
    )
    placeholder.pack(expand=True)

# Pertanyaan
question = tk.Label(main_frame, text="What animal is shown in the image?", font=("Arial", 14, "bold"))
question.pack(pady=(0, 10))

# Variable untuk jawaban
jawaban_var = tk.StringVar()

# Frame opsi jawaban
frame_opsi = tk.Frame(main_frame)
frame_opsi.pack(fill="x", pady=(10, 15))

options = [
    ("A. Cat", "a"),
    ("B. Lion", "b"),
    ("C. Dog", "c"),
    ("D. rhinoceros", "d"),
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
    rb.pack(fill="x", pady=2)

# Frame tombol
btn_frame = tk.Frame(main_frame)
btn_frame.pack(fill="x", pady=(10, 0))

btn_check = tk.Button(btn_frame, text="Back", command=kembali)
btn_check.pack(side="left", padx=(0, 5))

btn_check = tk.Button(btn_frame, text="Check Answer", command=cek_jawaban)
btn_check.pack(side="left", padx=(0, 5))

btn_next = tk.Button(btn_frame, text="Next Question", command=soal_selanjutnya)
btn_next.pack(side="left")

root.mainloop()