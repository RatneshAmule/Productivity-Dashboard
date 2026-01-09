
import tkinter as tk
from tkinter import messagebox, scrolledtext
from notes.note_manager import create_notes_table, add_note, get_notes, delete_note

def show_notes_dashboard(username):
    create_notes_table()

    def refresh_notes():
        for widget in frame_notes.winfo_children():
            widget.destroy()

        notes = get_notes(username)
        for note_id, title, content in notes:
            frame = tk.Frame(frame_notes, bd=1, relief="solid", padx=5, pady=5, bg="#ffffff")
            frame.pack(fill="x", pady=5, padx=5)

            tk.Label(frame, text=title, font=('Arial', 11, 'bold'), bg="#ffffff").pack(anchor='w')
            tk.Label(frame, text=content[:100] + "...", fg="gray", font=("Arial", 10), bg="#ffffff").pack(anchor='w')

            btn_del = tk.Button(frame, text="Delete", command=lambda nid=note_id: delete(nid), font=("Arial", 9), bg="#e74c3c", fg="white")
            btn_del.pack(anchor='e', pady=2)

    def save_note():
        title = entry_title.get().strip()
        content = text_content.get("1.0", tk.END).strip()

        if title and content:
            add_note(username, title, content)
            entry_title.delete(0, tk.END)
            text_content.delete("1.0", tk.END)
            refresh_notes()
        else:
            messagebox.showerror("Error", "Title and content cannot be empty.")

    def delete(note_id):
        delete_note(note_id)
        refresh_notes()

    win = tk.Toplevel()
    win.title(f"{username}'s Notes")
    win.geometry("500x600")
    win.configure(bg="#f2f2f2")

    tk.Label(win, text="Note Title:", font=("Arial", 11), bg="#f2f2f2").pack(pady=(10, 2))
    entry_title = tk.Entry(win, width=40, font=("Arial", 11))
    entry_title.pack(pady=5)

    tk.Label(win, text="Note Content:", font=("Arial", 11), bg="#f2f2f2").pack(pady=(10, 2))
    text_content = scrolledtext.ScrolledText(win, wrap=tk.WORD, height=8, font=("Arial", 11))
    text_content.pack(pady=5)

    tk.Button(win, text="Save Note", command=save_note, font=("Arial", 11), bg="#4CAF50", fg="white").pack(pady=10)

    frame_notes = tk.Frame(win, bg="#f2f2f2")
    frame_notes.pack(fill="both", expand=True, padx=10, pady=10)

    refresh_notes()
