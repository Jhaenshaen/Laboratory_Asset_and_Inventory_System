import json
import os
from datetime import date, timedelta

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "laboratory_asset_and_inventory.json")


STAFF_LIST = [
    {"staff_id": "1001", "full_name": "Red Leigh Gonzales",
     "email": "rgonzales@umindanao.edu.ph", "password": "gonzales1001"},
    {"staff_id": "2002", "full_name": "Brylle Apurada",
     "email": "bapurada@umindanao.edu.ph", "password": "apurada2002"},
    {"staff_id": "3003", "full_name": "Guen Francisco",
     "email": "gfrancisco@umindanao.edu.ph", "password": "francisco3003"},
]


def find_staff(staff_id):
    for staff in STAFF_LIST:
        if staff["staff_id"] == staff_id.strip():
            return staff
    return None


def check_login(staff_id, password):
    staff = find_staff(staff_id)
    if staff is not None and staff["password"] == password:
        return staff
    return None

def empty_data():
    return {"students": [], "inventory": [], "borrowings": [], "damages": []}


def load_data(path=DATA_FILE):
    if not os.path.exists(path):
        data = empty_data()
        save_data(data, path)
        return data

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("wrong file format")

    except (OSError, ValueError):
        print("The saved file could not be read. Starting with empty records.")
        return empty_data()

    for table in empty_data():
        data.setdefault(table, [])

    return data


def save_data(data, path=DATA_FILE):
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

        return True

    except OSError:
        print("Could not save the data file.")
        return False

def find_by_id(records, key, value):
    for record in records:
        if record[key].lower() == str(value).strip().lower():
            return record
    return None


def next_id(records, prefix):
    return f"{prefix}{len(records) + 1:03d}"


def is_valid_email(email):
    if " " in email or email.count("@") != 1:
        return False
    name, domain = email.split("@")
    return name != "" and "." in domain and not domain.startswith(".") and not domain.endswith(".")


def is_overdue(borrowing, today=None):
    today = today or date.today()
    due_date = date.fromisoformat(borrowing["expected_return_date"])
    return borrowing["status"] == "Borrowed" and due_date < today

def add_student(data, full_name, email, program):
    full_name, email, program = full_name.strip(), email.strip().lower(), program.strip()
    if full_name == "":
        raise ValueError("Full name cannot be empty.")
    if not is_valid_email(email):
        raise ValueError("Email is not valid (example: juan@umindanao.edu.ph).")
    if program == "":
        raise ValueError("Program cannot be empty.")
    for student in data["students"]:
        if student["email"] == email:
            raise ValueError("A student with this email already exists.")

    record = {"student_id": next_id(data["students"], "S"), "full_name": full_name,
              "email": email, "program": program}
    data["students"].append(record)
    return record


def add_item(data, item_name, category, quantity, unit):
    item_name, category, unit = item_name.strip(), category.strip(), unit.strip()
    if item_name == "" or category == "" or unit == "":
        raise ValueError("Item name, category and unit cannot be empty.")
    if quantity < 1:
        raise ValueError("Quantity must be at least 1.")
    for item in data["inventory"]:
        if item["item_name"].lower() == item_name.lower():
            raise ValueError("This item already exists.")

    record = {"item_id": next_id(data["inventory"], "I"), "item_name": item_name,
              "category": category, "total_quantity": quantity,
              "quantity_available": quantity, "unit": unit}
    data["inventory"].append(record)
    return record

def borrow_item(data, student_id, staff_id, item_id, quantity, days, today=None):
    student = find_by_id(data["students"], "student_id", student_id)
    item = find_by_id(data["inventory"], "item_id", item_id)
    if student is None:
        raise ValueError("Student ID not found.")
    if item is None:
        raise ValueError("Item ID not found.")
    if quantity < 1:
        raise ValueError("Quantity must be at least 1.")
    if quantity > item["quantity_available"]:
        raise ValueError(f"Not enough stock. Only {item['quantity_available']} available.")
    if days < 1:
        raise ValueError("Number of days must be at least 1.")

    today = today or date.today()
    record = {
        "borrowing_id": next_id(data["borrowings"], "B"),
        "student_id": student["student_id"],
        "staff_id": staff_id,
        "item_id": item["item_id"],
        "quantity": quantity,
        "borrow_date": str(today),
        "expected_return_date": str(today + timedelta(days=days)),
        "status": "Borrowed",
        "return_date": "",
    }
    item["quantity_available"] -= quantity   
    data["borrowings"].append(record)
    return record


def return_item(data, borrowing_id, damaged_count, remarks="", today=None):
    borrowing = find_by_id(data["borrowings"], "borrowing_id", borrowing_id)
    if borrowing is None:
        raise ValueError("Borrowing ID not found.")
    if borrowing["status"] != "Borrowed":
        raise ValueError("This borrowing was already returned.")
    if damaged_count < 0 or damaged_count > borrowing["quantity"]:
        raise ValueError(f"Damaged quantity must be from 0 to {borrowing['quantity']}.")

    today = today or date.today()
    item = find_by_id(data["inventory"], "item_id", borrowing["item_id"])
    item["quantity_available"] += borrowing["quantity"] - damaged_count
    borrowing["status"] = "Returned"
    borrowing["return_date"] = str(today)

    damage = None
    if damaged_count > 0:
        damage = {
            "damage_id": next_id(data["damages"], "D"),
            "borrowing_id": borrowing["borrowing_id"],
            "item_id": borrowing["item_id"],
            "quantity": damaged_count,
            "assessment": remarks.strip() or "Damaged",
            "replacement_status": "Pending",
            "resolution_date": "",
        }
        data["damages"].append(damage)
    return borrowing, damage


def replace_damaged(data, damage_id, today=None):
    damage = find_by_id(data["damages"], "damage_id", damage_id)
    if damage is None:
        raise ValueError("Damage ID not found.")
    if damage["replacement_status"] != "Pending":
        raise ValueError("This damage record is already resolved.")

    today = today or date.today()
    item = find_by_id(data["inventory"], "item_id", damage["item_id"])
    item["quantity_available"] += damage["quantity"]
    damage["replacement_status"] = "Replaced"
    damage["resolution_date"] = str(today)
    return damage