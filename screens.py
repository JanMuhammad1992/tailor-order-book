import tkinter as tk
from tkinter import messagebox,ttk
import database

BG = "#1b2a49"       # dark blue
FG = "white"
BTN = "#2f6fed"


def open_add_customer(parent):
    win = tk.Toplevel(parent)
    win.title("Add Customer")
    win.geometry("400x330")
    win.configure(bg=BG)

    tk.Label(win, text="Add Customer", font=("Arial", 18, "bold"),
             bg=BG, fg=FG).pack(pady=15)

    tk.Label(win, text="Name", bg=BG, fg=FG, font=("Arial", 12)).pack()
    name_entry = tk.Entry(win, font=("Arial", 12), width=30)
    name_entry.pack(pady=4)

    tk.Label(win, text="Phone", bg=BG, fg=FG, font=("Arial", 12)).pack()
    phone_entry = tk.Entry(win, font=("Arial", 12), width=30)
    phone_entry.pack(pady=4)

    tk.Label(win, text="Address", bg=BG, fg=FG, font=("Arial", 12)).pack()
    address_entry = tk.Entry(win, font=("Arial", 12), width=30)
    address_entry.pack(pady=4)

    def save():
        name = name_entry.get().strip()
        phone = phone_entry.get().strip()
        address = address_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning("Error", "Name aur Phone zaroori hain!")
            return

        database.add_customer(name, phone, address)
        messagebox.showinfo("Done", "Customer save ho gaya!")
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)

    tk.Button(win, text="Save", font=("Arial", 13, "bold"), bg=BTN, fg=FG,
              width=15, command=save).pack(pady=18)
def open_measurement(parent):
    customers = database.get_customers()
    if not customers:
        messagebox.showwarning("Error", "Pehle koi customer add karein!")
        return

    win = tk.Toplevel(parent)
    win.title("Measurement")
    win.geometry("420x520")
    win.configure(bg=BG)

    tk.Label(win, text="Measurement", font=("Arial", 18, "bold"),
             bg=BG, fg=FG).pack(pady=15)

    tk.Label(win, text="Customer", bg=BG, fg=FG, font=("Arial", 12)).pack()
    names = [f"{c[0]} - {c[1]} ({c[2]})" for c in customers]
    combo = ttk.Combobox(win, values=names, state="readonly",
                         font=("Arial", 12), width=28)
    combo.pack(pady=4)

    entries = {}
    for label in ["Qameez", "Shalwar", "Kurta", "Coat"]:
        tk.Label(win, text=label, bg=BG, fg=FG, font=("Arial", 12)).pack()
        e = tk.Entry(win, font=("Arial", 12), width=30)
        e.pack(pady=4)
        entries[label] = e

    def save():
        if not combo.get():
            messagebox.showwarning("Error", "Customer select karein!")
            return

        customer_id = int(combo.get().split(" - ")[0])
        database.save_measurement(
            customer_id,
            entries["Qameez"].get().strip(),
            entries["Shalwar"].get().strip(),
            entries["Kurta"].get().strip(),
            entries["Coat"].get().strip(),
        )
        messagebox.showinfo("Done", "Measurement save ho gayi!")
        for e in entries.values():
            e.delete(0, tk.END)

    tk.Button(win, text="Save", font=("Arial", 13, "bold"), bg=BTN, fg=FG,
              width=15, command=save).pack(pady=18)