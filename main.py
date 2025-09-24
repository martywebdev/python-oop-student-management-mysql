from database.seeder import Seeder
# DO NON GUI TASKS BEFORE INTIALIZING QApplication
print("Seeding database...")
try:
    Seeder().seed()
except Exception as e:
    print("Exception during seeding in main.py:", e)
    import traceback
    traceback.print_exc()
print("Database seeded.")

from PyQt6.QtWidgets import QApplication, QDialog
import sys
from controller.authentication_controller import AuthController
from views.auth.login import LoginDialog
from controller.student_controller import StudentController
from views.student.main import StudentWindow

print("Creating QApplication...")
app = QApplication(sys.argv)
print("QApplication created.")

print("Starting authentication...")
auth = AuthController()
login = LoginDialog(auth)
print("Showing login dialog...")
if login.exec() == QDialog.DialogCode.Accepted and login.success:
    print("Login successful.")
    controller = StudentController()
    student_view = StudentWindow(controller)
    student_view.show()
    print("Student window shown. Entering app event loop.")
    sys.exit(app.exec())
else:
    print("Login failed or cancelled")
    sys.exit(0)
