# Import the modules needed to read JSON files, work with file paths, and handle dates.
import json
import os
from datetime import date

# Import the database and service classes used to manage laboratory records.
from src.database.database import Database, DatabaseError
from src.services.lab_service import LabService


# Get the main project folder and set the folders where JSON files will be searched.
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEARCH_FOLDERS = [os.path.join(ROOT, "data"), ROOT]

# Set the names of the JSON files used to load the initial data.
STAFF_FILE_NAME = "laboratory_staff.json"
DATA_FILE_NAME = "laboratory_asset_and_inventory.json"

# Set the default staff accounts that will be added if no staff JSON file is found.
STAFF_LIST = [
    {"staff_id": "1001", "full_name": "Red Leigh Gonzales",
     "email": "rgonzales@umindanao.edu.ph", "password": "gonzales1001"},
    {"staff_id": "2002", "full_name": "Brylle Apurada",
     "email": "bapurada@umindanao.edu.ph", "password": "apurada2002"},
    {"staff_id": "3003", "full_name": "Guen Francisco",
     "email": "gfrancisco@umindanao.edu.ph", "password": "francisco3003"},
]

# Set the default categories for laboratory items.
DEFAULT_CATEGORIES = [("EQP", "Equipment"), ("GLS", "Glassware"), ("CON", "Consumables")]

# List the errors that can be handled when adding records.
ERRORS = (ValueError, DatabaseError, KeyError, TypeError)


# Search for the given JSON file in the data folder and project folder.
def find_file(file_name):
    """Return the full path of a JSON file in data/ or the project folder, or None."""
    for folder in SEARCH_FOLDERS:
        path = os.path.join(folder, file_name)
        if os.path.exists(path):
            return path
    return None


# Read the contents of a JSON file and return the default value if it cannot be read.
def read_json(file_name, default):
    path = find_file(file_name)
    if path is None:
        return default
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, ValueError):
        print(f"{file_name} could not be read. It was skipped.")
        return default


# Display a message when a record cannot be added to the database.
def skip(what, record, error):
    print(f"Skipped {what} {record}: {error}")


# Load the staff, categories, students, inventory, and transaction records into the database.
def seed(service):
    # Read the staff list from the JSON file or use the default staff accounts.
    staff_list = read_json(STAFF_FILE_NAME, STAFF_LIST)
    if not isinstance(staff_list, list):
        staff_list = STAFF_LIST

    # Add each staff member to the database.
    for s in staff_list:
        try:
            service.add_staff(s["staff_id"], s["full_name"], s["email"], s["password"])
        except ERRORS as error:
            skip("staff", s.get("staff_id"), error)

    # Add the default categories if they do not already exist.
    for category_id, name in DEFAULT_CATEGORIES:
        if service.get_category(category_id) is None and service.get_category_by_name(name) is None:
            service.add_category(category_id, name)

    # Read the student and inventory records from the JSON file.
    data = read_json(DATA_FILE_NAME, {})
    if not isinstance(data, dict):
        data = {}

    # Add the student records to the database.
    for s in data.get("students", []):
        try:
            service.add_student(s["student_id"], s["full_name"], s["email"], s["program"])
        except ERRORS as error:
            skip("student", s.get("student_id"), error)

    ''' Add the inventory records and save their new database item IDs.
    Every item starts with ALL units available; replaying the borrowings, returns and
    replacements below brings "Available" back to the same number as in the JSON file. '''
    item_ids = {}         
    for i in data.get("inventory", []):
        try:
            category = service.get_or_create_category(i["category"])
            item = service.add_item(category.category_id, i["item_name"],
                                    i["total_quantity"], i["unit"])
            item_ids[str(i["item_id"])] = item.item_id
        except ERRORS as error:
            skip("item", i.get("item_id"), error)

    # Group damage records by borrowing ID so they can be matched with their borrowings.
    damages_by_borrowing = {}
    for d in data.get("damages", []):
        damages_by_borrowing[str(d["borrowing_id"])] = d

    # Add the borrowing records using their original borrowing and due dates.
    for b in data.get("borrowings", []):
        try:
            borrow_date = date.fromisoformat(b["borrow_date"])
            due_date = date.fromisoformat(b["expected_return_date"])
            days = (due_date - borrow_date).days
            item_id = item_ids[str(b["item_id"])]
            borrowing = service.borrow_item(int(b["student_id"]), int(b["staff_id"]), item_id,
                                            int(b["quantity"]), days, today=borrow_date)
        except ERRORS as error:
            skip("borrowing", b.get("borrowing_id"), error)
            continue

        # Skip the return process if the borrowing has not been returned.
        if b.get("status") != "Returned":
            continue

        # Process the return and include any damage or replacement records.
        try:
            damage = damages_by_borrowing.get(str(b["borrowing_id"]))
            damaged = int(damage["quantity"]) if damage else 0
            remarks = damage["assessment"] if damage else ""
            return_date = (date.fromisoformat(b["return_date"]) if b.get("return_date")
                           else borrow_date)
            _, new_damage = service.return_borrowing(borrowing.borrowing_id, int(b["staff_id"]),
                                                     damaged, remarks, today=return_date)

            # Replace the damaged item if its replacement status is marked as Replaced.
            if damage and damage.get("replacement_status") == "Replaced" and new_damage:
                resolved = (date.fromisoformat(damage["resolution_date"])
                            if damage.get("resolution_date") else return_date)
                service.replace_damaged(new_damage.damage_id, today=resolved)
        except ERRORS as error:
            skip("return of borrowing", b.get("borrowing_id"), error)


# Run this part only when the file is opened directly.
if __name__ == "__main__":
    # Create the data folder if it does not exist yet.
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)

    # Connect to the laboratory database.
    db = Database(os.path.join(ROOT, "data", "laboratory_asset_and_inventory.db"))
    try:
        # Create the service object that handles the system's records.
        service = LabService(db)

        # Check if the database already contains staff records before loading the JSON data.
        if service.list_staff():
            print("The database already has data. Delete data/laboratory_asset_and_inventory.db first.")
        else:
            # Load the records from the JSON files into the database.
            seed(service)
            print("Data from the JSON files loaded.")

    except DatabaseError as error:
        # Display an error message if the database cannot load the records.
        print(f"Could not load the data: {error}")

    finally:
        # Close the database connection after the loading process.
        db.close()

