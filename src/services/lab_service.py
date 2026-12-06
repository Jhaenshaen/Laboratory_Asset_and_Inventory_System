from datetime import date, timedelta

from src.database.database import Database, DatabaseError
from src.models.models import (Student, LabStaff, Category, LabItem, Borrowing, BorrowingDetail,
                    ReturnRecord, DamageRecord, clean_whole_number, clean_date, EMAIL_PATTERN)


# Manage the system operations and connect them to the database.
class LabService:
    # Set up the service using the database connection.
    def __init__(self, db: Database):
        self.db = db

# CRUD Operations for Students

    # Add a new student after checking the information and saving it to the database.
    def add_student(self, student_id, full_name, email, program):
        """Same checks and messages as add_student() in the prototype."""
        student_id = clean_whole_number(student_id, "ID", 1, digits=6)
        student_id = str(student_id).strip()
        if not student_id:
            raise ValueError("School-issued student ID is required.")
        if student_id.isdigit() and self.get_student(int(student_id)) is not None:
            raise ValueError("This student ID is already registered. Select the existing student.")
        student = Student(student_id, full_name, email, program)   # checks name, email, program
        if self.db.query_one("SELECT 1 FROM student WHERE lower(StudentEmail) = ?",
                             (student.email,)):
            raise ValueError("A student with this email already exists.")
        self.db.execute(
            "INSERT INTO student (StudentID, StudentFullName, StudentEmail, Program) "
            "VALUES (?, ?, ?, ?)",
            (student.id, student.full_name, student.email, student.program))
        return student

    # Find a student using the student ID.
    def get_student(self, student_id):
        row = self.db.query_one("SELECT * FROM student WHERE StudentID = ?", (student_id,))
        return Student.from_row(row) if row else None

    # Get all student records from the database.
    def list_students(self):
        rows = self.db.query_all("SELECT * FROM student ORDER BY StudentFullName")
        return [Student.from_row(r) for r in rows]

    # Update the details of an existing student.
    def update_student(self, student_id, full_name, email, program):
        student = self.get_student(student_id)
        if student is None:
            raise ValueError("Student ID not found.")
        student.full_name, student.email, student.program = full_name, email, program
        self.db.execute(
            "UPDATE student SET StudentFullName = ?, StudentEmail = ?, Program = ? "
            "WHERE StudentID = ?",
            (student.full_name, student.email, student.program, student.id))
        return student

    # Delete a student using the student ID.
    def delete_student(self, student_id):
        cursor = self.db.execute("DELETE FROM student WHERE StudentID = ?", (student_id,))
        if cursor.rowcount == 0:
            raise ValueError("Student ID not found.")

# CRUD Operations for Staff

    # Add a new staff account after checking the details.
    def add_staff(self, staff_id, full_name, email, password):
        """Same checks and messages as register_staff() in the prototype."""
        staff_id, full_name = str(staff_id).strip(), str(full_name).strip()
        email, password = str(email).strip().lower(), str(password).strip()
        if not all((staff_id, full_name, email, password)):
            raise ValueError("All staff fields are required.")
        if not EMAIL_PATTERN.match(email):
            raise ValueError("Please enter a valid email address.")
        if staff_id.isdigit() and self.get_staff(int(staff_id)) is not None:
            raise ValueError("This staff ID is already registered.")
        if self.db.query_one("SELECT 1 FROM laboratory_staff WHERE lower(StaffEmail) = ?", (email,)):
            raise ValueError("This email is already registered.")
        staff = LabStaff.create(staff_id, full_name, email, password)
        self.db.execute(
            "INSERT INTO laboratory_staff (StaffID, StaffName, StaffEmail, PasswordHash) "
            "VALUES (?, ?, ?, ?)",
            (staff.id, staff.full_name, staff.email, staff.password_hash))
        return staff

    # Find a staff member using the staff ID.
    def get_staff(self, staff_id):
        row = self.db.query_one("SELECT * FROM laboratory_staff WHERE StaffID = ?", (staff_id,))
        return LabStaff.from_row(row) if row else None

    # Get all staff records from the database.
    def list_staff(self):
        rows = self.db.query_all("SELECT * FROM laboratory_staff ORDER BY StaffID")
        return [LabStaff.from_row(r) for r in rows]

    # Check the staff ID and password to log in.
    def login(self, staff_id, password):
        """Return the LabStaff object if the ID and password are correct, otherwise None."""
        try:
            staff = self.get_staff(int(staff_id))
        except (TypeError, ValueError):
            return None
        if staff is not None and staff.check_password(password):
            return staff
        return None

    # Update the name and email of a staff member.
    def update_staff(self, staff_id, full_name, email):
        staff = self.get_staff(staff_id)
        if staff is None:
            raise ValueError("Staff ID not found.")
        staff.full_name, staff.email = full_name, email
        self.db.execute("UPDATE laboratory_staff SET StaffName = ?, StaffEmail = ? WHERE StaffID = ?",
                        (staff.full_name, staff.email, staff.id))
        return staff

    # Change the password of a staff account.
    def change_password(self, staff_id, new_password):
        new_hash = LabStaff.hash_password(new_password)
        cursor = self.db.execute("UPDATE laboratory_staff SET PasswordHash = ? WHERE StaffID = ?",
                                 (new_hash, staff_id))
        if cursor.rowcount == 0:
            raise ValueError("Staff ID not found.")

    # Delete a staff account using the staff ID.
    def delete_staff(self, staff_id):
        cursor = self.db.execute("DELETE FROM laboratory_staff WHERE StaffID = ?", (staff_id,))
        if cursor.rowcount == 0:
            raise ValueError("Staff ID not found.")

# CRUD Operations for Categories

    # Create a new item category and save it to the database.
    def add_category(self, category_id, name):
        category = Category(category_id, name)
        self.db.execute("INSERT INTO category (CategoryID, CategoryName) VALUES (?, ?)",
                        (category.category_id, category.name))
        return category

    # Find a category using its ID.
    def get_category(self, category_id):
        row = self.db.query_one("SELECT * FROM category WHERE CategoryID = ?",
                                (str(category_id).upper(),))
        return Category.from_row(row) if row else None

    # Get all item categories from the database.
    def list_categories(self):
        rows = self.db.query_all("SELECT * FROM category ORDER BY CategoryName")
        return [Category.from_row(r) for r in rows]

    # Find a category using its name.
    def get_category_by_name(self, name):
        row = self.db.query_one("SELECT * FROM category WHERE lower(CategoryName) = ?",
                                (str(name).strip().lower(),))
        return Category.from_row(row) if row else None

    # Find an existing category or create it if it does not exist.
    def get_or_create_category(self, name):
        """The prototype stored the category NAME (for example "Glassware") on each item.
        The database needs a category row, so we find it by name or create it
        with a short ID made from the first letters (Glassware -> GLA, GLA2, ...)."""
        name = str(name).strip()
        category = self.get_category_by_name(name)
        if category is not None:
            return category
        letters = "".join(ch for ch in name.upper() if ch.isalnum())[:3] or "CAT"
        new_id, number = letters, 2
        while self.get_category(new_id) is not None:
            new_id = f"{letters}{number}"
            number += 1
        return self.add_category(new_id, name)

    # Change the name of an existing category.
    def update_category(self, category_id, new_name):
        category = self.get_category(category_id)
        if category is None:
            raise ValueError("Category ID not found.")
        category.name = new_name
        self.db.execute("UPDATE category SET CategoryName = ? WHERE CategoryID = ?",
                        (category.name, category.category_id))
        return category

    # Delete a category using its ID.
    def delete_category(self, category_id):
        cursor = self.db.execute("DELETE FROM category WHERE CategoryID = ?",
                                 (str(category_id).upper(),))
        if cursor.rowcount == 0:
            raise ValueError("Category ID not found.")


    # Add a new item to the inventory with its full quantity available.
    def add_item(self, category_id, name, total_quantity, unit, item_id=None):
        """A new item starts with all of its units available."""
        item = LabItem(item_id, category_id, name, total_quantity, total_quantity, unit)
        cursor = self.db.execute(
            "INSERT INTO laboratory_items "
            "(ItemID, CategoryID, ItemName, TotalQuantity, QuantityAvailable, UnitType) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (item_id, item.category_id, item.name, item.total_quantity,
             item.quantity_available, item.unit))
        return self.get_item(cursor.lastrowid)

    # Check the item details, create its category if needed, and add it to the inventory.
    def add_inventory_item(self, item_name, category, quantity, unit):
        """Same checks and messages as add_item() in the prototype.
        `category` is the category NAME typed or chosen in the GUI."""
        item_name, category, unit = str(item_name).strip(), str(category).strip(), str(unit).strip()
        if item_name == "" or category == "" or unit == "":
            raise ValueError("Item name, category and unit cannot be empty.")
        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")
        for item in self.list_items():
            if item.name.lower() == item_name.lower():
                raise ValueError("This item already exists.")
        with self.db.transaction():
            category_row = self.get_or_create_category(category)
            return self.add_item(category_row.category_id, item_name, quantity, unit)

    # Find an inventory item using its ID.
    def get_item(self, item_id):
        row = self.db.query_one("SELECT * FROM laboratory_items WHERE ItemID = ?", (item_id,))
        return LabItem.from_row(row) if row else None

    # Get all items from the inventory.
    def list_items(self):
        rows = self.db.query_all("SELECT * FROM laboratory_items ORDER BY ItemID")
        return [LabItem.from_row(r) for r in rows]

    # Update the category, name, or unit of an inventory item.
    def update_item(self, item_id, category_id, name, unit):
        """Edits the descriptive fields only. Stock changes only through borrow/return/replace."""
        item = self.get_item(item_id)
        if item is None:
            raise ValueError("Item ID not found.")
        item.category_id, item.name, item.unit = category_id, name, unit
        self.db.execute(
            "UPDATE laboratory_items SET CategoryID = ?, ItemName = ?, UnitType = ? WHERE ItemID = ?",
            (item.category_id, item.name, item.unit, item.item_id))
        return item

    # Delete an inventory item using its ID.
    def delete_item(self, item_id):
        cursor = self.db.execute("DELETE FROM laboratory_items WHERE ItemID = ?", (item_id,))
        if cursor.rowcount == 0:
            raise ValueError("Item ID not found.")

    # Save the item's available quantity in the database.
    def _save_stock(self, item):
        self.db.execute("UPDATE laboratory_items SET QuantityAvailable = ? WHERE ItemID = ?",
                        (item.quantity_available, item.item_id))


    # Create a borrowing record, save its items, and reduce the available stock.
    def borrow(self, student_id, staff_id, lines, days, today=None):
        """Create one borrowing with one or more item lines.

        lines: list of (item_id, quantity, condition_before) tuples.
        All steps run in ONE transaction: if any line fails (for example, not enough
        stock), nothing is saved and the stock stays exactly as it was.
        """
        if not lines:
            raise ValueError("Add at least one item to the borrowing.")
        if clean_whole_number(days, "Number of days") < 1:
            raise ValueError("Number of days must be at least 1.")
        days = int(days)
        if days > 30:
            raise ValueError("Days cannot be more than 30.")
        if self.get_student(student_id) is None:
            raise ValueError("Student ID not found.")
        if self.get_staff(staff_id) is None:
            raise ValueError("Staff ID not found.")

        today = today or date.today()
        due = today + timedelta(days=days)

        with self.db.transaction():
            cursor = self.db.execute(
                "INSERT INTO borrowing (StudentID, StaffID, BorrowDate, ExpectedReturnDate) "
                "VALUES (?, ?, ?, ?)",
                (student_id, staff_id, today.isoformat(), due.isoformat()))
            borrowing = Borrowing(cursor.lastrowid, student_id, staff_id, today, due)

            for item_id, quantity, condition in lines:
                item = self.get_item(item_id)
                if item is None:
                    raise ValueError("Item ID not found.")
                item.reduce_stock(quantity)                       # raises if not enough stock
                cursor = self.db.execute(
                    "INSERT INTO borrowing_detail "
                    "(BorrowingID, ItemID, QuantityBorrowed, ItemConditionBefore) VALUES (?, ?, ?, ?)",
                    (borrowing.borrowing_id, item_id, quantity,
                     str(condition).strip() or "good condition"))
                borrowing.add_detail(BorrowingDetail(cursor.lastrowid, borrowing.borrowing_id,
                                                     item_id, quantity, condition))
                self._save_stock(item)
        return borrowing

    # Process the borrowing of one item after checking the student, item, quantity, and loan period.
    def borrow_item(self, student_id, staff_id, item_id, quantity, days, today=None):
        """Prototype borrow_item(): one item per borrowing, same checks in the same order."""
        if self.get_student(student_id) is None:
            raise ValueError("Student ID not found.")
        item = self.get_item(item_id)
        if item is None:
            raise ValueError("Item ID not found.")
        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")
        if quantity > item.quantity_available:
            raise ValueError(f"Not enough stock. Only {item.quantity_available} available.")
        if days < 1:
            raise ValueError("Number of days must be at least 1.")
        return self.borrow(student_id, staff_id, [(item_id, quantity, "good condition")],
                           days, today)

    # Find a borrowing detail using its ID.
    def get_detail(self, detail_id):
        row = self.db.query_one("SELECT * FROM borrowing_detail WHERE BorrowingDetailID = ?",
                                (detail_id,))
        return BorrowingDetail.from_row(row) if row else None

    # Load a borrowing record together with its borrowed items.
    def _load_borrowing(self, row):
        borrowing = Borrowing.from_row(row)
        detail_rows = self.db.query_all(
            "SELECT * FROM borrowing_detail WHERE BorrowingID = ? ORDER BY BorrowingDetailID",
            (borrowing.borrowing_id,))
        for detail_row in detail_rows:
            borrowing.add_detail(BorrowingDetail.from_row(detail_row))
        return borrowing

    # Find a borrowing record using its ID.
    def get_borrowing(self, borrowing_id):
        row = self.db.query_one("SELECT * FROM borrowing WHERE BorrowingID = ?", (borrowing_id,))
        return self._load_borrowing(row) if row else None

    # Get all borrowing records with their item details.
    def list_borrowings(self):
        rows = self.db.query_all("SELECT * FROM borrowing ORDER BY BorrowingID")
        return [self._load_borrowing(r) for r in rows]

    # Check if all items in a borrowing have been returned.
    def is_fully_returned(self, borrowing):
        for detail in borrowing.details:
            if self.get_return_for_detail(detail.detail_id) is None:
                return False
        return True

    # Get borrowing records that are past their due date and not fully returned.
    def list_overdue(self, today=None):
        return [b for b in self.list_borrowings()
                if b.is_overdue(self.is_fully_returned(b), today)]

    # Change the expected return date of a borrowing.
    def update_due_date(self, borrowing_id, new_date):
        borrowing = self.get_borrowing(borrowing_id)
        if borrowing is None:
            raise ValueError("Borrowing ID not found.")
        borrowing.change_expected_return_date(new_date)
        self.db.execute("UPDATE borrowing SET ExpectedReturnDate = ? WHERE BorrowingID = ?",
                        (borrowing.expected_return_date.isoformat(), borrowing_id))
        return borrowing

    # Cancel a borrowing that has no return records and restore its stock.
    def delete_borrowing(self, borrowing_id):
        """Cancel a borrowing that has no returns yet; the borrowed stock goes back on the shelf."""
        borrowing = self.get_borrowing(borrowing_id)
        if borrowing is None:
            raise ValueError("Borrowing ID not found.")
        if any(self.get_return_for_detail(d.detail_id) for d in borrowing.details):
            raise ValueError("This borrowing already has a return record and cannot be deleted.")
        with self.db.transaction():
            for detail in borrowing.details:
                item = self.get_item(detail.item_id)
                item.restore_stock(detail.quantity_borrowed)
                self._save_stock(item)
            self.db.execute("DELETE FROM borrowing_detail WHERE BorrowingID = ?", (borrowing_id,))
            self.db.execute("DELETE FROM borrowing WHERE BorrowingID = ?", (borrowing_id,))


    # Find the return record for a borrowing detail.
    def get_return_for_detail(self, detail_id):
        row = self.db.query_one("SELECT * FROM return_record WHERE BorrowingDetailID = ?", (detail_id,))
        return ReturnRecord.from_row(row) if row else None

    # Get all return records from the database.
    def list_returns(self):
        rows = self.db.query_all("SELECT * FROM return_record ORDER BY ReturnID")
        return [ReturnRecord.from_row(r) for r in rows]

    # Find a damage record using its ID.
    def get_damage(self, damage_id):
        row = self.db.query_one("SELECT * FROM damage_item WHERE DamageRecordID = ?", (damage_id,))
        return DamageRecord.from_row(row) if row else None

    # Get all damage records from the database.
    def list_damages(self):
        rows = self.db.query_all("SELECT * FROM damage_item ORDER BY DamageRecordID")
        return [DamageRecord.from_row(r) for r in rows]

    # Record the return of an item and save any damage details.
    def return_item(self, detail_id, staff_id, quantity_returned, damaged_quantity=0,
                    damage_assessment="", remarks="", status="Completed", today=None):
        """Record the return of one borrowed item line.

        quantity_returned = good units handed back (they go back to stock now).
        damaged_quantity  = broken units (they go back to stock only after replace_damage()).
        status = free text typed by the staff (for example 'partially returned').
        """
        detail = self.get_detail(detail_id)
        if detail is None:
            raise ValueError("Borrowing detail ID not found.")
        if self.get_staff(staff_id) is None:
            raise ValueError("Staff ID not found.")
        if self.get_return_for_detail(detail_id) is not None:
            raise ValueError("This item line was already returned.")

        quantity_returned = clean_whole_number(quantity_returned, "Quantity returned", 0)
        damaged_quantity = clean_whole_number(damaged_quantity, "Damaged quantity", 0)
        if quantity_returned + damaged_quantity > detail.quantity_borrowed:
            raise ValueError(f"Returned plus damaged units cannot be more than "
                             f"{detail.quantity_borrowed} (the quantity borrowed).")
        if damaged_quantity > 0 and not str(damage_assessment).strip():
            raise ValueError("Describe the damage.")

        status = str(status).strip() if status else "Completed"

        today = today or date.today()
        with self.db.transaction():
            cursor = self.db.execute(
                "INSERT INTO return_record "
                "(BorrowingDetailID, StaffID, ReturnDate, QuantityReturned, ReturnStatus, Remarks) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (detail_id, staff_id, today.isoformat(), quantity_returned, status, remarks))
            record = ReturnRecord(cursor.lastrowid, detail_id, staff_id, today,
                                  quantity_returned, status, remarks)

            if quantity_returned > 0:
                item = self.get_item(detail.item_id)
                item.restore_stock(quantity_returned)
                self._save_stock(item)

            damage = None
            if damaged_quantity > 0:
                cursor = self.db.execute(
                    "INSERT INTO damage_item (BorrowingDetailID, QuantityDamaged, DamageAssessment) "
                    "VALUES (?, ?, ?)",
                    (detail_id, damaged_quantity, damage_assessment.strip()))
                damage = DamageRecord(cursor.lastrowid, detail_id, damaged_quantity, damage_assessment)
        return record, damage

    # Process the return of all items in a borrowing and record damaged items.
    def return_borrowing(self, borrowing_id, staff_id, damaged_count, remarks="", today=None):
        """Prototype return_item(): return the WHOLE borrowing at once.
        Good units go back to stock now; damaged units get a damage record
        (assessment = the remarks, or "Damaged" if left blank)."""
        borrowing = self.get_borrowing(borrowing_id)
        if borrowing is None:
            raise ValueError("Borrowing ID not found.")
        if self.is_fully_returned(borrowing):
            raise ValueError("This borrowing was already returned.")
        total = sum(d.quantity_borrowed for d in borrowing.details)
        if damaged_count < 0 or damaged_count > total:
            raise ValueError(f"Damaged quantity must be from 0 to {total}.")
        assessment = str(remarks).strip() or "Damaged"
        damage = None
        left_to_assign = damaged_count
        for detail in borrowing.details:
            if self.get_return_for_detail(detail.detail_id) is not None:
                continue
            damaged_here = min(left_to_assign, detail.quantity_borrowed)
            left_to_assign -= damaged_here
            _, new_damage = self.return_item(detail.detail_id, staff_id,
                                             detail.quantity_borrowed - damaged_here,
                                             damaged_here, assessment, str(remarks).strip(),
                                             today=today)
            damage = damage or new_damage
        return borrowing, damage

    # Call the function that marks a damaged item as replaced.
    def replace_damaged(self, damage_id, today=None):
        """Prototype name for replace_damage()."""
        return self.replace_damage(damage_id, today)

    # Mark a damaged item as replaced and add the replaced quantity back to stock.
    def replace_damage(self, damage_id, today=None):
        """Mark a damage as replaced and put the replaced units back into stock."""
        damage = self.get_damage(damage_id)
        if damage is None:
            raise ValueError("Damage ID not found.")
        today = clean_date(today, "Date") if today else date.today()
        damage.mark_replaced(today)                               # raises if already replaced
        detail = self.get_detail(damage.detail_id)
        with self.db.transaction():
            self.db.execute(
                "UPDATE damage_item SET ReplacementStatus = ?, ResolutionDate = ? "
                "WHERE DamageRecordID = ?",
                (damage.replacement_status, damage.resolution_date.isoformat(), damage_id))
            item = self.get_item(detail.item_id)
            item.restore_stock(damage.quantity_damaged)
            self._save_stock(item)
        return damage
