from auth.register import create_user_table
from tasks.todo_manager import create_task_table
from auth.gui_auth import show_login_window
import threading
import time
from reminders.reminder_manager import get_due_reminders
from plyer import notification

from expenses.expense_gui import show_expense_window



def setup_database():
    create_user_table()
    create_task_table()

if __name__ == "__main__":
    setup_database()
    show_login_window()
    
def start_reminder_checker(username):
    def check_loop():
        while True:
            reminders = get_due_reminders(username)
            for _, msg in reminders:
                notification.notify(
                    title="⏰Reminder",
                    message=msg,
                    timeout=10
                )
            time.sleep(60)  # Check every minute

    t = threading.Thread(target=check_loop, daemon=True)
    t.start()