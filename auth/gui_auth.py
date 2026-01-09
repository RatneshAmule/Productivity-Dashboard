import tkinter as tk
from tkinter import messagebox
from auth.register import register_user, create_user_table
from auth.login import login_user
from tasks.todo_gui import show_todo_dashboard
from dashboard.main_menu import show_main_menu
from assets.styles import default_font 
def show_login_window():
    create_user_table()  # Ensure table exists before login

    def handle_login():
        username = entry_user.get()
        password = entry_pass.get()
        if login_user(username, password):
            messagebox.showinfo("Success", "Login successful!")
            window.destroy()
            show_main_menu(username)
        else:
            messagebox.showerror("Failed", "Invalid credentials")

    def open_register():
        window.destroy()
        show_register_window()

    window = tk.Tk()
    window.title("Login")
    window.geometry("300x200")

    tk.Label(window, text="Username", font=default_font).pack(pady=(10, 2))
    entry_user = tk.Entry(window, font=default_font, width=30)
    entry_user.pack(pady=(0, 10))


    tk.Label(window, text="Password").pack()
    entry_pass = tk.Entry(window, show="*")
    entry_pass.pack()

    tk.Button(window, text="Login", command=handle_login, font=default_font, width=25).pack(pady=5)

    tk.Button(window, text="Go to Register", command=open_register).pack()

    window.mainloop()

def show_register_window():
    create_user_table()  # Ensure table exists before registration

    def handle_register():
        username = entry_user.get()
        password = entry_pass.get()
        if register_user(username, password):
            messagebox.showinfo("Success", "User registered successfully!")
            window.destroy()
            show_login_window()
        else:
            messagebox.showerror("Failed", "Username already exists")

    def open_login():
        window.destroy()
        show_login_window()

    window = tk.Tk()
    window.title("Register")
    window.geometry("300x200")

    tk.Label(window, text="New Username").pack()
    entry_user = tk.Entry(window)
    entry_user.pack()

    tk.Label(window, text="New Password").pack()
    entry_pass = tk.Entry(window, show="*")
    entry_pass.pack()

    tk.Button(window, text="Register", command=handle_register).pack(pady=5)
    tk.Button(window, text="Go to Login", command=open_login).pack()

    window.mainloop()