import tkinter as tk
from kuis_matematika import buka_kuis

def buka_menu():

    menu = tk.Tk()
    menu.title("Menu Utama")
    menu.geometry("400x300")

    tk.Label(
        menu,
        text="Aplikasi Kuis SD",
        font=("Arial",16,"bold")
    ).pack(pady=20)

    tk.Button(
        menu,
        text="Kuis Matematika",
        width=20,
        command=buka_kuis
    ).pack(pady=10)

    tk.Button(
        menu,
        text="Keluar",
        width=20,
        command=menu.destroy
    ).pack(pady=10)

    menu.mainloop()