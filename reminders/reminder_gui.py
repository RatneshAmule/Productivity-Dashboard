import tkinter as tk
from tkinter import messagebox
from reminders.reminder_manager import create_reminder_table, add_reminder
from datetime import datetime

def show_reminder_window(username):
    create_reminder_table()

    def save():
        msg = entry_msg.get()
        dt = entry_time.get()
        try:
            datetime.strptime(dt, "%Y-%m-%d %H:%M")
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD HH:MM")
            return

        if msg and dt:
            add_reminder(username, msg, dt)
            entry_msg.delete(0, tk.END)
            entry_time.delete(0, tk.END)
            messagebox.showinfo("Saved", "Reminder added successfully")

    win = tk.Toplevel()
    win.title("Add Reminder")
    win.geometry("300x200")

    tk.Label(win, text="Reminder Message:").pack()
    entry_msg = tk.Entry(win, width=30)
    entry_msg.pack(pady=5)

    tk.Label(win, text="Remind At (YYYY-MM-DD HH:MM):").pack()
    entry_time = tk.Entry(win, width=25)
    entry_time.pack(pady=5)

    tk.Button(win, text="Save Reminder", command=save).pack(pady=10)
