
import tkinter as tk
from tkinter import ttk, messagebox
from expenses.expense_manager import create_expense_table, add_expense, get_expenses

def show_expense_window(username):
    create_expense_table()

    def save():
        try:
            amt = float(entry_amt.get())
            cat = combo_cat.get()
            note = entry_note.get()
            if cat == "":
                raise ValueError
            add_expense(username, amt, cat, note)
            messagebox.showinfo("Saved", "Expense saved!")
            entry_amt.delete(0, tk.END)
            entry_note.delete(0, tk.END)
            refresh()
        except:
            messagebox.showerror("Error", "Enter valid amount and category.")

    def refresh():
        for row in tree.get_children():
            tree.delete(row)
        for amt, cat, note, date in get_expenses(username):
            tree.insert("", "end", values=(amt, cat, note, date))

    win = tk.Toplevel()
    win.title("💰 Expense Tracker")
    win.geometry("600x450")
    win.configure(bg="#f2f2f2")

    tk.Label(win, text="Amount:", font=("Arial", 11), bg="#f2f2f2").grid(row=0, column=0, padx=10, pady=5, sticky='e')
    entry_amt = tk.Entry(win, font=("Arial", 11))
    entry_amt.grid(row=0, column=1, pady=5)

    tk.Label(win, text="Category:", font=("Arial", 11), bg="#f2f2f2").grid(row=1, column=0, padx=10, pady=5, sticky='e')
    combo_cat = ttk.Combobox(win, values=["Food", "Travel", "Bills", "Shopping", "Other"], font=("Arial", 11))
    combo_cat.grid(row=1, column=1, pady=5)

    tk.Label(win, text="Note:", font=("Arial", 11), bg="#f2f2f2").grid(row=2, column=0, padx=10, pady=5, sticky='e')
    entry_note = tk.Entry(win, font=("Arial", 11))
    entry_note.grid(row=2, column=1, pady=5)

    tk.Button(win, text="Save Expense", command=save, font=("Arial", 11), bg="#4CAF50", fg="white").grid(row=3, column=1, pady=10)

    tree = ttk.Treeview(win, columns=("Amount", "Category", "Note", "Date"), show="headings")
    for col in ("Amount", "Category", "Note", "Date"):
        tree.heading(col, text=col)
        tree.column(col, width=130)
    tree.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    refresh()
