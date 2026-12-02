from Laboratory_Asset_and_Inventory import (
    STAFF_LIST, check_login, load_data, save_data, find_by_id, is_overdue,
    add_student, add_item, borrow_item, return_item, replace_damaged,
)

def ask_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print(f"Please type a number (digits only).")
            continue

        if number < minimum or number > maximum:
            print(f"Please type a number from {minimum} to {maximum}.")
        else:
            return number


def show_table(headers, rows):
    if not rows:
        print("(nothing here yet)")
        return
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))
    line = "  ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
    print("  " + line)
    print("  " + "-" * len(line))
    for row in rows:
        print("  " + "  ".join(str(c).ljust(widths[i]) for i, c in enumerate(row)))


def login():
    print("--- LOGIN ---")
    
    while True:
        staff_id = input("Staff ID: ").strip()
        password = input("Password: ").strip()  

        staff = check_login(staff_id, password)
        if staff is not None:
            print(f"\nLogin successful. Welcome, {staff['full_name']}!")
            return staff
        
        print("\033\n[91mWrong Staff ID or password. Please try again.\033[0m\n")


def screen_students(data):
    print("\n--- STUDENTS ---")
    rows = [(s["student_id"], s["full_name"], s["email"], s["program"]) for s in data["students"]]
    show_table(("ID", "Full name", "Email", "Program"), rows)


def screen_add_student(data):
    print("\n--- REGISTER A STUDENT ---")
    full_name = input("Full name: ")
    email = input("Email: ")
    program = input("Program: ")
    try:
        student = add_student(data, full_name, email, program)
    except ValueError as error:
        print(f"\033\n[91m {error}\033[0m")
        return
    save_data(data)
    print(f"\033\n[92mStudent {student['student_id']} added successfully.\033[0m")


def screen_inventory(data):
    print("\n--- INVENTORY ---")
    rows = [(i["item_id"], i["item_name"], i["category"], i["quantity_available"],
             i["total_quantity"], i["unit"]) for i in data["inventory"]]
    show_table(("ID", "Item", "Category", "Available", "Total", "Unit"), rows)


def screen_add_item(data):
    print("\n--- ADD A LABORATORY ITEM ---")
    item_name = input("Item name: ")
    category = input("Category: ")
    quantity = ask_number("Total quantity: ", 1, 10000)
    unit = input("Unit: ")
    try:
        item = add_item(data, item_name, category, quantity, unit)
    except ValueError as error:
        print(f"\033\n[91m{error}\033[0m")
        return
    save_data(data)
    print(f"\033\n[92mItem {item['item_id']} added successfully.\033[0m")

def screen_borrowings(data):
    print("\n--- BORROWINGS ---")
    rows = []
    for b in data["borrowings"]:
        student = find_by_id(data["students"], "student_id", b["student_id"])
        item = find_by_id(data["inventory"], "item_id", b["item_id"])
        status = "OVERDUE" if is_overdue(b) else b["status"]
        rows.append((b["borrowing_id"], student["full_name"], item["item_name"], b["quantity"],
                     b["borrow_date"], b["expected_return_date"], status))
    show_table(("ID", "Student", "Item", "Qty", "Borrowed", "Due", "Status"), rows)


def screen_borrow(data, staff):
    print("\n--- BORROW AN ITEM ---")
    if not data["students"] or not data["inventory"]:
        print("  Add at least one student and one item first.")
        return
    screen_students(data)
    student_id = input("Student ID: ").strip()
    screen_inventory(data)
    item_id = input("Item ID: ").strip()
    quantity = ask_number("Quantity: ", 1, 100000)
    days = ask_number("Borrow for how many days: ", 1, 30)
    try:
        record = borrow_item(data, student_id, staff["staff_id"], item_id, quantity, days)
    except ValueError as error:
        print(f"\033\n[91m{error}\033[0m")
        return
    save_data(data)
    print(f"\033[92mDone! Borrowing {record['borrowing_id']} saved. "
      f"Return by {record['expected_return_date']}.\033[0m")


def screen_return(data):
    print("\n--- RETURN AN ITEM ---")
    if not any(b["status"] == "Borrowed" for b in data["borrowings"]):
        print("\033\n[93mNothing to return. No items are currently borrowed.\033[0m")
        return
    screen_borrowings(data)
    borrowing_id = input("Borrowing ID to return: ").strip()
    borrowing = find_by_id(data["borrowings"], "borrowing_id", borrowing_id)
    if borrowing is None:
        print("\033[91mBorrowing ID not found.\033[0m")
        return
    if borrowing["status"] != "Borrowed":
        print("\033\n[91mThis borrowing was already returned.\033[0m")
        return
    damaged = ask_number(f"How many are damaged (0-{borrowing['quantity']})? ",
                         0, borrowing["quantity"])
    remarks = ""
    if damaged > 0:
        remarks = input("Describe the damage: ")
    try:
        _, damage = return_item(data, borrowing["borrowing_id"], damaged, remarks)
    except ValueError as error:
        print(f"\033\n[91m{error}\033[0m")
        return
    save_data(data)
    print("\033\n[92mItem returned successfully.\033[0m")
    if damage:
        print(f"\033\n[93mDamage record {damage['damage_id']} created (Pending).\033[0m")


def screen_damages(data):
    print("\n--- DAMAGED ITEMS ---")
    rows = []
    for d in data["damages"]:
        item = find_by_id(data["inventory"], "item_id", d["item_id"])
        rows.append((d["damage_id"], item["item_name"], d["quantity"], d["assessment"],
                     d["replacement_status"], d["resolution_date"] or "-"))
    show_table(("ID", "Item", "Qty", "Damage", "Status", "Resolved on"), rows)
    if not any(d["replacement_status"] == "Pending" for d in data["damages"]):
        return

    answer = input("Type a Damage ID to mark it as replaced: ").strip()
    if answer == "":
        return
    try:
        replace_damaged(data, answer)
    except ValueError as error:
        print(f"\033\n[91m{error}\033[0m")
        return
    save_data(data)
    print("Marked as replaced. The items are back in stock.")


def screen_staff():
    print("\n--- LABORATORY STAFF ---")
    rows = [(s["staff_id"], s["full_name"], s["email"]) for s in STAFF_LIST] 
    show_table(("ID", "Full name", "Email"), rows)


def main():
    print("=" * 50)
    print("  LABORATORY ASSET AND INVENTORY SYSTEM ")
    print("=" * 50)

    staff = login()
    data = load_data()

    while True:
        print("\n============ MAIN MENU ============")
        print("STUDENTS")
        print("  1. View students")
        print("  2. Register a student")
        print("INVENTORY")
        print("  3. View inventory")
        print("  4. Add a item")
        print("TRANSACTIONS")
        print("  5. Borrow an item")
        print("  6. Return an item")
        print("  7. View borrowings")
        print("DAMAGES")
        print("  8. View damaged items")
        print("STAFF")
        print("  9. View staff")
        print("  0. Logout")
        choice = ask_number("Choose: ", 0, 9)

        if choice == 1:
            screen_students(data)
        elif choice == 2:
            screen_add_student(data)
        elif choice == 3:
            screen_inventory(data)
        elif choice == 4:
            screen_add_item(data)
        elif choice == 5:
            screen_borrow(data, staff)
        elif choice == 6:
            screen_return(data)
        elif choice == 7:
            screen_borrowings(data)
        elif choice == 8:
            screen_damages(data)
        elif choice == 9:
            screen_staff()
        else:
            save_data(data)
            print("Logged out. Data saved. Thank you for using the system!")
            return


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")