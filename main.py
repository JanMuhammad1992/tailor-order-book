import tkinter as tk
from tkinter import messagebox
import database
import screens


def coming_soon():
    messagebox.showinfo("Info", "Ye screen agle step mein banegi.")


database.create_tables()

root = tk.Tk()
root.title("Tailor Measurement & Order Book")
root.geometry("450x470")
root.configure(bg=screens.BG)

tk.Label(root, text="Tailor Order Book", font=("Arial", 22, "bold"),
         bg=screens.BG, fg=screens.FG).pack(pady=25)

buttons = [
    ("Add Customer", lambda: screens.open_add_customer(root)),
    ("Measurement", lambda: screens.open_measurement(root)),
    ("New Order", lambda: screens.open_new_order(root)),
    ("Order List", lambda: screens.open_order_list(root)),
    ("Search", lambda: screens.open_search(root)),
]

for text, action in buttons:
    tk.Button(root, text=text, font=("Arial", 14, "bold"), bg=screens.BTN,
              fg=screens.FG, width=22, height=2,
              command=action).pack(pady=7)

root.mainloop()