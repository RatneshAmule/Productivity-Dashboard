import tkinter as tk
from tasks.todo_gui import show_todo_dashboard
from notes.note_gui import show_notes_dashboard
from reminders.reminder_gui import show_reminder_window
from expenses.expense_gui import show_expense_window
from dashboard.home_widget import show_home_widget

def show_main_menu(username):
    win = tk.Tk()
    win.title(f"📋 Welcome {username}")
    win.geometry("350x400")

    tk.Label(win, text="📘 Productivity Dashboard", font=("Arial", 14, "bold")).pack(pady=15)

    tk.Button(win, text="📝 Open To-Do List", width=25, command=lambda: show_todo_dashboard(username)).pack(pady=10)
    tk.Button(win, text="📒 Open Notes", width=25, command=lambda: show_notes_dashboard(username)).pack(pady=10)
    tk.Button(win, text="🔔 Add Reminder", width=25, command=lambda: show_reminder_window(username)).pack(pady=10)

    # Placeholder for future features:
    tk.Button(win, text="💰 Expense Tracker", width=25, command=lambda: show_expense_window(username)).pack(pady=10)
    tk.Button(win, text="🌤️ Weather + Quote", width=25,
          command=lambda: show_home_widget(username, "Bhopal", "ef203c73fd25b9f6c6c775abf10bdd12")).pack(pady=10)

    tk.Button(win, text="🚪 Exit", command=win.quit).pack(pady=20)
    
    win.mainloop()
