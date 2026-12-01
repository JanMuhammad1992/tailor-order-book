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
def open_new_order(parent):
    customers = database.get_customers()
    if not customers:
        messagebox.showwarning("Error", "Pehle koi customer add karein!")
        return

    win = tk.Toplevel(parent)
    win.title("New Order")
    win.geometry("420x520")
    win.configure(bg=BG)

    tk.Label(win, text="New Order", font=("Arial", 18, "bold"),
             bg=BG, fg=FG).pack(pady=15)

    tk.Label(win, text="Customer", bg=BG, fg=FG, font=("Arial", 12)).pack()
    names = [f"{c[0]} - {c[1]} ({c[2]})" for c in customers]
    combo = ttk.Combobox(win, values=names, state="readonly",
                         font=("Arial", 12), width=28)
    combo.pack(pady=4)

    tk.Label(win, text="Cloth Type", bg=BG, fg=FG, font=("Arial", 12)).pack()
    cloth_combo = ttk.Combobox(
        win, values=["Qameez Shalwar", "Kurta", "Coat", "Waistcoat", "Other"],
        font=("Arial", 12), width=28)
    cloth_combo.pack(pady=4)

    tk.Label(win, text="Rate", bg=BG, fg=FG, font=("Arial", 12)).pack()
    rate_entry = tk.Entry(win, font=("Arial", 12), width=30)
    rate_entry.pack(pady=4)

    tk.Label(win, text="Advance", bg=BG, fg=FG, font=("Arial", 12)).pack()
    advance_entry = tk.Entry(win, font=("Arial", 12), width=30)
    advance_entry.pack(pady=4)

    balance_label = tk.Label(win, text="Balance: 0", bg=BG, fg="#ffd54f",
                             font=("Arial", 14, "bold"))
    balance_label.pack(pady=10)

    def update_balance(event=None):
        try:
            rate = float(rate_entry.get() or 0)
            advance = float(advance_entry.get() or 0)
            balance_label.config(text=f"Balance: {rate - advance:g}")
        except ValueError:
            balance_label.config(text="Balance: -")

    rate_entry.bind("<KeyRelease>", update_balance)
    advance_entry.bind("<KeyRelease>", update_balance)

    def save():
        if not combo.get() or not cloth_combo.get().strip():
            messagebox.showwarning("Error", "Customer aur Cloth Type zaroori hain!")
            return

        try:
            rate = float(rate_entry.get())
            advance = float(advance_entry.get() or 0)
        except ValueError:
            messagebox.showwarning("Error", "Rate aur Advance sirf number hon!")
            return

        if advance > rate:
            messagebox.showwarning("Error", "Advance rate se zyada nahi ho sakta!")
            return

        customer_id = int(combo.get().split(" - ")[0])
        database.add_order(customer_id, cloth_combo.get().strip(), rate, advance)
        messagebox.showinfo("Done", "Order save ho gaya!")
        cloth_combo.set("")
        rate_entry.delete(0, tk.END)
        advance_entry.delete(0, tk.END)
        balance_label.config(text="Balance: 0")

    tk.Button(win, text="Save", font=("Arial", 13, "bold"), bg=BTN, fg=FG,
              width=15, command=save).pack(pady=12)
def open_order_list(parent):
    win = tk.Toplevel(parent)
    win.title("Order List")
    win.geometry("850x480")
    win.configure(bg=BG)

    tk.Label(win, text="Order List", font=("Arial", 18, "bold"),
             bg=BG, fg=FG).pack(pady=12)

    columns = ("ID", "Name", "Phone", "Cloth", "Rate", "Advance", "Balance", "Status")
    tree = ttk.Treeview(win, columns=columns, show="headings", height=14)
    widths = [40, 130, 110, 130, 80, 80, 80, 90]
    for col, w in zip(columns, widths):
        tree.heading(col, text=col)
        tree.column(col, width=w, anchor="center")
    tree.pack(padx=15, pady=5, fill="both", expand=True)

    def load():
        for item in tree.get_children():
            tree.delete(item)
        for row in database.get_orders():
            tree.insert("", tk.END, values=row)

    load()

    bottom = tk.Frame(win, bg=BG)
    bottom.pack(pady=12)

    tk.Label(bottom, text="New Status:", bg=BG, fg=FG,
             font=("Arial", 12)).grid(row=0, column=0, padx=5)
    status_combo = ttk.Combobox(bottom, values=["pending", "ready", "delivered"],
                                state="readonly", font=("Arial", 12), width=12)
    status_combo.grid(row=0, column=1, padx=5)

    def update():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Error", "Pehle list mein se order select karein!")
            return
        if not status_combo.get():
            messagebox.showwarning("Error", "Status select karein!")
            return

        order_id = tree.item(selected[0])["values"][0]
        database.update_status(order_id, status_combo.get())
        messagebox.showinfo("Done", "Status update ho gaya!")
        load()

    tk.Button(bottom, text="Update Status", font=("Arial", 12, "bold"),
              bg=BTN, fg=FG, command=update).grid(row=0, column=2, padx=10)
def open_search(parent):
    win = tk.Toplevel(parent)
    win.title("Search")
    win.geometry("750x600")
    win.configure(bg=BG)

    tk.Label(win, text="Search Customer", font=("Arial", 18, "bold"),
             bg=BG, fg=FG).pack(pady=12)

    tk.Label(win, text="Naam ya Phone likhein:", bg=BG, fg=FG,
             font=("Arial", 12)).pack()
    search_entry = tk.Entry(win, font=("Arial", 13), width=35)
    search_entry.pack(pady=5)

    # Customers table
    cols = ("ID", "Name", "Phone", "Address")
    tree = ttk.Treeview(win, columns=cols, show="headings", height=6)
    for col, w in zip(cols, [50, 180, 150, 250]):
        tree.heading(col, text=col)
        tree.column(col, width=w, anchor="center")
    tree.pack(padx=15, pady=8, fill="x")

    # Details area
    details = tk.Label(win, text="Customer select karein...", bg=BG, fg="#ffd54f",
                       font=("Arial", 12, "bold"), justify="left", anchor="w")
    details.pack(padx=15, pady=5, fill="x")

    order_cols = ("Order ID", "Cloth", "Rate", "Advance", "Balance", "Status")
    order_tree = ttk.Treeview(win, columns=order_cols, show="headings", height=6)
    for col in order_cols:
        order_tree.heading(col, text=col)
        order_tree.column(col, width=100, anchor="center")
    order_tree.pack(padx=15, pady=8, fill="x")

    def do_search(event=None):
        for item in tree.get_children():
            tree.delete(item)
        for row in database.search_customers(search_entry.get().strip()):
            tree.insert("", tk.END, values=row)

    def show_details(event=None):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0])["values"]
        customer_id = values[0]

        m = database.get_customer_measurement(customer_id)
        if m:
            text = (f"Measurement:\nQameez: {m[0]}   Shalwar: {m[1]}\n"
                    f"Kurta: {m[2]}   Coat: {m[3]}")
        else:
            text = "Measurement: abhi save nahi hui."
        details.config(text=text)

        for item in order_tree.get_children():
            order_tree.delete(item)
        for row in database.get_customer_orders(customer_id):
            order_tree.insert("", tk.END, values=row)

    search_entry.bind("<KeyRelease>", do_search)
    tree.bind("<<TreeviewSelect>>", show_details)
    do_search()