# Import the tools needed to work with folders, files, and system functions.
import os
import sys
import traceback

# Get the location of the main project folder.
ROOT = os.path.dirname(os.path.abspath(__file__))

# Add the project folder so Python can find the other files.
sys.path.insert(0, ROOT)

# Import the tools used to create the application and login window.
from PyQt5.QtWidgets import QApplication, QDialog

# Import the database, sample data, service, and main window classes.
from src.database.database import Database, DatabaseError
from src.database.seed_data import seed
from src.services.lab_service import LabService
from src.gui.main_window import LoginDialog, MainWindow, STYLE

# Set the folder and file path where the database will be stored.
DATA_FOLDER = os.path.join(ROOT, "data")
DB_PATH = os.path.join(DATA_FOLDER, "laboratory_asset_and_inventory.db")


# Start and manage the application.
def main():

    # Create the data folder if it does not exist yet.
    os.makedirs(DATA_FOLDER, exist_ok=True)

    # Connect to the database and create the service used by the system.
    db = Database(DB_PATH)
    service = LabService(db)

    # Check if the database has any staff records.
    if len(service.list_staff()) == 0:
        try:
            # Load the sample data if there are no staff records.
            seed(service)
            print("First run: sample data loaded.")

        # Display an error if the sample data cannot be loaded.
        except DatabaseError as error:
            print("Could not load sample data:", error)

    # Create the main application and apply its design.
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)

    # Keep showing the login window until the user exits the application.
    while True:

        # Open the login window and check if the login is successful.
        login = LoginDialog(service)
        if login.exec_() != QDialog.Accepted:
            break

        # Open the main window using the logged-in staff account.
        window = MainWindow(service, login.staff)
        window.show()

        # Run the main application window.
        app.exec_()

        # Exit the loop if the user did not log out.
        if not window.logged_out:
            break

    # Close the database connection when the application ends.
    db.close()


# Run the main function when this file is started.
if __name__ == "__main__":
    try:
        main()

    # Display the error details if the program encounters an unexpected problem.
    except Exception:
        traceback.print_exc()

        # Wait for the user to press Enter before closing the program.
        input("\nThe program crashed (see the error above). Press Enter to close...")