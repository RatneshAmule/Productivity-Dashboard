# Productivity-Dashboard
This is a **desktop-based productivity application** built using **Python**.  
The idea behind this project was simple: instead of using multiple apps for tasks, notes, reminders, and expenses — everything should be available in **one single application**.

This project is completely **offline**, uses **SQLite**, and can be converted into a **Windows .exe** file.



## What This Project Does

After login, the user gets access to a personal dashboard where they can:

- Manage daily tasks
- Write and save notes
- Set reminders with notifications
- Track daily expenses
- (Optional) View weather and motivational quotes

Each user’s data is stored **separately and securely**.



## Features Explained Simply

### Login & Registration
- User can create a new account
- Passwords are **encrypted**, not stored in plain text
- SQLite database is used for storage



### To-Do List
- Add new tasks
- Mark tasks as completed
- Delete tasks
- Tasks are saved user-wise



### Notes Section
- Write personal notes
- Notes are scrollable and saved permanently
- Each note belongs to the logged-in user



### Reminder System
- User can set reminders with date & time
- Desktop notifications appear automatically
- Runs in background using threading



### Expense Tracker
- Add daily expenses
- Choose category (Food, Travel, Bills, etc.)
- View expense history in table format



### Weather & Quotes (Optional)
- Live weather using API
- Random motivational quotes
- Used mainly to demonstrate API integration



## Technologies Used

- **Python** – core language
- **Tkinter** – desktop GUI
- **SQLite** – local database
- **hashlib** – password encryption
- **threading** – background reminder checker
- **plyer** – desktop notifications
- **requests** – API calls
- **PyInstaller** – convert project to EXE
