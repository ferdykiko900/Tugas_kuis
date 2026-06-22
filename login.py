import tkinter as tk
from tkinter import messagebox
from menu import buka_menu

def cek_login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "admin" and password == "123":
        root.destroy()
        buka_menu()
    else:
        messagebox.showerror(
            "Error",
            "Username atau Password Salah"
        )

root = tk.Tk()
root.title("Login")
root.geometry("300x200")

tk.Label(root, text="Username").pack(pady=5)

entry_user = tk.Entry(root)
entry_user.pack()

tk.Label(root, text="Password").pack(pady=5)

entry_pass = tk.Entry(root, show="*")
entry_pass.pack()

tk.Button(
    root,
    text="Login",
    command=cek_login
).pack(pady=15)

root.mainloop()