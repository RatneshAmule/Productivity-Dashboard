
import tkinter as tk
from tasks.todo_manager import create_task_table, add_task, get_tasks, delete_task, toggle_task_completion
from notes.note_gui import show_notes_dashboard 
from reminders.reminder_gui import show_reminder_window
from reminders.reminder_manager import create_reminder_table, get_due_reminders
from plyer import notification
import threading, time

def show_todo_dashboard(username):
    create_task_table()
    create_reminder_table()

    def refresh_list():
        for widget in frame_tasks.winfo_children():
            widget.destroy()

        tasks = get_tasks(username)
        for task_id, task, completed in tasks:
            var = tk.BooleanVar(value=completed)

            cb = tk.Checkbutton(frame_tasks, text=task, variable=var, command=lambda tid=task_id: toggle(tid), font=("Arial", 11))
            cb.pack(anchor='w', pady=2)

            btn_del = tk.Button(frame_tasks, text="🗑", command=lambda tid=task_id: remove(tid), font=("Arial", 9), bg="#e74c3c", fg="white")
            btn_del.pack(anchor='e', pady=2)

    def add():
        task = entry_task.get()
        if task.strip() != "":
            add_task(username, task)
            entry_task.delete(0, tk.END)
            refresh_list()

    def toggle(task_id):
        toggle_task_completion(task_id)
        refresh_list()

    def remove(task_id):
        delete_task(task_id)
        refresh_list()

    def start_reminder_checker():
        def check_loop():
            while True:
                reminders = get_due_reminders(username)
                for _, msg in reminders:
                    notification.notify(title="⏰ Reminder", message=msg, timeout=10)
                time.sleep(60)
        threading.Thread(target=check_loop, daemon=True).start()

    start_reminder_checker()

    win = tk.Tk()
    win.title(f"{username}'s To-Do List")
    win.geometry("400x550")
    win.configure(bg="#f2f2f2")

    tk.Label(win, text=f"Welcome {username}", font=("Arial", 13, "bold"), bg="#f2f2f2").pack(pady=10)

    entry_task = tk.Entry(win, width=30, font=("Arial", 11))
    entry_task.pack(pady=5)

    tk.Button(win, text="Add Task", command=add, font=("Arial", 11), bg="#4CAF50", fg="white").pack(pady=3)
    tk.Button(win, text="🔔 Add Reminder", command=lambda: show_reminder_window(username), font=("Arial", 11)).pack(pady=3)
    tk.Button(win, text="📝 Open Notes", command=lambda: show_notes_dashboard(username), font=("Arial", 11)).pack(pady=10)

    frame_tasks = tk.Frame(win, bg="#f2f2f2")
    frame_tasks.pack(fill="both", expand=True)

    refresh_list()
    win.mainloop()
