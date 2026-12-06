# Import tools for password hashing, file paths, text checking, and date handling.
import hashlib
import os
import re
from datetime import date

# Set the pattern used to check email addresses.
EMAIL_PATTERN = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")

# Remove extra spaces and check that the text is not empty.
def clean_text(value, label, letters_only=False):
    text = str(value).strip()

    if not text:
        raise ValueError(f"{label} is required.")

    if letters_only and not all(char.isalpha() or char.isspace() for char in text):
        raise ValueError(f"{label} must contain letters only.")

    return text


# Clean the email address and check if it has a valid format.
def clean_email(value):
    value = str(value).strip().lower()
    if not EMAIL_PATTERN.match(value):
        raise ValueError("Email is not valid (example: juan@gmail.com).")
    return value


# Check that the value is a whole number and meets the minimum amount.
def clean_whole_number(value, label, minimum=0, digits=None):
    text = str(value).strip()
    try:
        number = int(text)
    except (TypeError, ValueError):
        raise ValueError(f"{label} must be an integer.")
    # Optional exact length, digits 0-9 only (rejects "12_345", "+12345", full-width digits)
    if digits is not None and not (text.isascii() and text.isdigit() and len(text) == digits):
        raise ValueError(f"{label} must be exactly {digits} digits.")
    if number < minimum:
        raise ValueError(f"{label} must be at least {minimum}.")
    return number


# Convert the value into a date and check its format.
def clean_date(value, label):
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise ValueError(f"{label} must be a date in YYYY-MM-DD format.")


# Store the basic information of a person.
class Person:

    # Set the person's ID, full name, and email address.
    def __init__(self, person_id, full_name, email):
        self._id = clean_whole_number(person_id, "ID", 1)
        self._full_name = clean_text(full_name, "Full name")
        self._email = clean_email(email)

    @property
    # Return the person's ID.
    def id(self):
        return self._id

    @property
    # Return the person's full name.
    def full_name(self):
        return self._full_name

    @full_name.setter
    # Update the person's full name after checking it.
    def full_name(self, value):
        self._full_name = clean_text(value, "Full name")

    @property
    # Return the person's email address.
    def email(self):
        return self._email

    @email.setter
    # Update the person's email after checking its format.
    def email(self, value):
        self._email = clean_email(value)

    # Return the person's role.
    def get_role(self):
        return "Person"

    # Return the person's details as text.
    def display_info(self):
        return f"{self._id} | {self._full_name} | {self._email}"


# Store student information and program details.
class Student(Person):

    # Set the student's details and program.
    def __init__(self, student_id, full_name, email, program):
        super().__init__(student_id, full_name, email)
        self._program = clean_text(program, "Program")

    @property
    # Return the student's program.
    def program(self):
        return self._program

    @program.setter
    # Update the student's program.
    def program(self, value):
        self._program = clean_text(value, "Program")

    # Return the role as Student.
    def get_role(self):
        return "Student"

    # Return the student's details, including the program.
    def display_info(self):
        return f"{super().display_info()} | {self._program}"

    @classmethod
    # Create a Student object using a database row.
    def from_row(cls, row):
        return cls(row["StudentID"], row["StudentFullName"], row["StudentEmail"], row["Program"])


# Store laboratory staff information and handle password checking.
class LabStaff(Person):
    """A laboratory staff member who logs in and processes transactions."""

    MIN_PASSWORD_LENGTH = 6

    # Set the staff member's details and saved password hash.
    def __init__(self, staff_id, full_name, email, password_hash):
        super().__init__(staff_id, full_name, email)
        self._password_hash = password_hash

    @property
    # Return the saved password hash.
    def password_hash(self):
        return self._password_hash

    @staticmethod
    # Check the password length and convert the password into a secure hash.
    def hash_password(password, salt=None):
        """Return 'salt$hash'. The plain password itself is never stored."""
        password = str(password)
        if len(password) < LabStaff.MIN_PASSWORD_LENGTH:
            raise ValueError(f"Password must be at least {LabStaff.MIN_PASSWORD_LENGTH} characters.")
        salt = salt or os.urandom(16).hex()
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 100_000)
        return f"{salt}${digest.hex()}"

    @classmethod
    # Create a staff member and hash the given password.
    def create(cls, staff_id, full_name, email, plain_password):
        """Build a new staff member from a plain password (it is hashed here)."""
        return cls(staff_id, full_name, email, cls.hash_password(plain_password))

    # Check whether the entered password matches the saved password hash.
    def check_password(self, plain_password):
        salt = self._password_hash.split("$")[0]
        try:
            return self.hash_password(plain_password, salt) == self._password_hash
        except ValueError:
            return False

    # Return the role as Laboratory Staff.
    def get_role(self):
        return "Laboratory Staff"

    @classmethod
    # Create a LabStaff object using a database row.
    def from_row(cls, row):
        return cls(row["StaffID"], row["StaffName"], row["StaffEmail"], row["PasswordHash"])
    
# Store the ID and name of an inventory category.
class Category:
    # Set the category ID and name.
    def __init__(self, category_id, name):
        self._category_id = clean_text(category_id, "Category ID").upper()
        self._name = clean_text(name, "Category name")

    @property
    # Return the category ID.
    def category_id(self):
        return self._category_id

    @property
    # Return the category name.
    def name(self):
        return self._name

    @name.setter
    # Update the category name after checking it.
    def name(self, value):
        self._name = clean_text(value, "Category name")

    @classmethod
    # Create a Category object using a database row.
    def from_row(cls, row):
        return cls(row["CategoryID"], row["CategoryName"])


# Store laboratory item details and manage its stock quantity.
class LabItem:
    """A laboratory item. Stock can only change through reduce_stock / restore_stock."""

    # Set the item details and check that the available quantity does not exceed the total quantity.
    def __init__(self, item_id, category_id, name, total_quantity, quantity_available, unit):
        self._item_id = item_id
        self._category_id = clean_text(category_id, "Category").upper()
        self._name = clean_text(name, "Item name")
        self._total_quantity = clean_whole_number(total_quantity, "Total quantity", 0)
        self._quantity_available = clean_whole_number(quantity_available, "Available quantity", 0)
        self._unit = clean_text(unit, "Unit")
        if self._quantity_available > self._total_quantity:
            raise ValueError("Available quantity cannot be more than the total quantity.")

    @property
    # Return the item ID.
    def item_id(self):
        return self._item_id

    @property
    # Return the item's category ID.
    def category_id(self):
        return self._category_id

    @category_id.setter
    # Update the item's category ID.
    def category_id(self, value):
        self._category_id = clean_text(value, "Category").upper()

    @property
    # Return the item name.
    def name(self):
        return self._name

    @name.setter
    # Update the item name.
    def name(self, value):
        self._name = clean_text(value, "Item name")

    @property
    # Return the item's unit.
    def unit(self):
        return self._unit

    @unit.setter
    # Update the item's unit.
    def unit(self, value):
        self._unit = clean_text(value, "Unit")

    @property
    # Return the total quantity of the item.
    def total_quantity(self):
        return self._total_quantity

    @property
    # Return the quantity currently available.
    def quantity_available(self):
        return self._quantity_available

    # Subtract the borrowed quantity from the available stock.
    def reduce_stock(self, quantity):
        quantity = clean_whole_number(quantity, "Quantity", 1)
        if quantity > self._quantity_available:
            raise ValueError(f"Not enough stock. Only {self._quantity_available} available.")
        self._quantity_available -= quantity

    # Add the returned quantity back to the available stock.
    def restore_stock(self, quantity):
        quantity = clean_whole_number(quantity, "Quantity", 1)
        if self._quantity_available + quantity > self._total_quantity:
            raise ValueError("Restoring this quantity would be more than the total quantity.")
        self._quantity_available += quantity

    @classmethod
    # Create a LabItem object using a database row.
    def from_row(cls, row):
        return cls(row["ItemID"], row["CategoryID"], row["ItemName"], row["TotalQuantity"],
                   row["QuantityAvailable"], row["UnitType"])


# Store the details of an item included in a borrowing record.
class BorrowingDetail:

    # Set the borrowing detail information and borrowed quantity.
    def __init__(self, detail_id, borrowing_id, item_id, quantity_borrowed, condition_before="good condition"):
        self._detail_id = detail_id
        self._borrowing_id = borrowing_id
        self._item_id = item_id
        self._quantity_borrowed = clean_whole_number(quantity_borrowed, "Quantity", 1)
        self._condition_before = str(condition_before).strip() or "good condition"

    @property
    # Return the borrowing detail ID.
    def detail_id(self):
        return self._detail_id

    @property
    # Return the borrowing record ID.
    def borrowing_id(self):
        return self._borrowing_id

    @property
    # Return the item ID.
    def item_id(self):
        return self._item_id

    @property
    # Return the quantity borrowed.
    def quantity_borrowed(self):
        return self._quantity_borrowed

    @property
    # Return the item's condition before borrowing.
    def condition_before(self):
        return self._condition_before

    @classmethod
    # Create a BorrowingDetail object using a database row.
    def from_row(cls, row):
        return cls(row["BorrowingDetailID"], row["BorrowingID"], row["ItemID"],
                   row["QuantityBorrowed"], row["ItemConditionBefore"])


# Store a borrowing record and manage its return date and item details.
class Borrowing:

    # Set the borrowing information and check that the expected return date is valid.
    def __init__(self, borrowing_id, student_id, staff_id, borrow_date, expected_return_date):
        self._borrowing_id = borrowing_id
        self._student_id = student_id
        self._staff_id = staff_id
        self._borrow_date = clean_date(borrow_date, "Borrow date")
        self._expected_return_date = clean_date(expected_return_date, "Expected return date")
        if self._expected_return_date < self._borrow_date:
            raise ValueError("Expected return date cannot be before the borrow date.")
        self._details = []

    @property
    # Return the borrowing ID.
    def borrowing_id(self):
        return self._borrowing_id

    @property
    # Return the student ID.
    def student_id(self):
        return self._student_id

    @property
    # Return the staff ID.
    def staff_id(self):
        return self._staff_id

    @property
    # Return the date the item was borrowed.
    def borrow_date(self):
        return self._borrow_date

    @property
    # Return the expected return date.
    def expected_return_date(self):
        return self._expected_return_date

    @property
    # Return a copy of the borrowed item details.
    def details(self):
        return list(self._details)  # a copy, so outside code cannot change the list directly

    # Add an item detail to the borrowing record.
    def add_detail(self, detail):
        self._details.append(detail)

    # Update the expected return date after checking it.
    def change_expected_return_date(self, new_date):
        new_date = clean_date(new_date, "Expected return date")
        if new_date < self._borrow_date:
            raise ValueError("Expected return date cannot be before the borrow date.")
        self._expected_return_date = new_date

    # Check whether the borrowing is overdue and not fully returned.
    def is_overdue(self, fully_returned, today=None):
        today = today or date.today()
        return (not fully_returned) and self._expected_return_date < today

    @classmethod
    # Create a Borrowing object using a database row.
    def from_row(cls, row):
        return cls(row["BorrowingID"], row["StudentID"], row["StaffID"],
                   row["BorrowDate"], row["ExpectedReturnDate"])


# Store the details of an item's return.
class ReturnRecord:
    # Set the return details and check the return date, quantity, and status.
    def __init__(self, return_id, detail_id, staff_id, return_date, quantity_returned, status, remarks=""):
        self._return_id = return_id
        self._detail_id = detail_id
        self._staff_id = staff_id
        self._return_date = clean_date(return_date, "Return date")
        self._quantity_returned = clean_whole_number(quantity_returned, "Quantity returned", 0)
        self._status = clean_text(status, "Return status")   # free text typed by the staff
        self._remarks = remarks or ""

    @property
    # Return the return record ID.
    def return_id(self):
        return self._return_id

    @property
    # Return the borrowing detail ID.
    def detail_id(self):
        return self._detail_id

    @property
    # Return the staff ID that handled the return.
    def staff_id(self):
        return self._staff_id

    @property
    # Return the date the item was returned.
    def return_date(self):
        return self._return_date

    @property
    # Return the quantity returned.
    def quantity_returned(self):
        return self._quantity_returned

    @property
    # Return the item's condition or return status.
    def status(self):
        return self._status

    @property
    # Return the remarks added to the return record.
    def remarks(self):
        return self._remarks

    @classmethod
    # Create a ReturnRecord object using a database row.
    def from_row(cls, row):
        return cls(row["ReturnID"], row["BorrowingDetailID"], row["StaffID"], row["ReturnDate"],
                   row["QuantityReturned"], row["ReturnStatus"], row["Remarks"])


# Store damaged item details and its replacement status.
class DamageRecord:
    PENDING = "Pending Replacement"
    REPLACED = "Replaced"

    # Set the damage details and check the quantity and replacement status.
    def __init__(self, damage_id, detail_id, quantity_damaged, assessment,
                 replacement_status="Pending Replacement", resolution_date=None):
        self._damage_id = damage_id
        self._detail_id = detail_id
        self._quantity_damaged = clean_whole_number(quantity_damaged, "Damaged quantity", 1)
        self._assessment = clean_text(assessment, "Damage description")
        if replacement_status not in (self.PENDING, self.REPLACED):
            raise ValueError("Replacement status must be 'Pending Replacement' or 'Replaced'.")
        self._replacement_status = replacement_status
        self._resolution_date = clean_date(resolution_date, "Resolution date") if resolution_date else None

    @property
    # Return the damage record ID.
    def damage_id(self):
        return self._damage_id

    @property
    # Return the borrowing detail ID linked to the damage.
    def detail_id(self):
        return self._detail_id

    @property
    # Return the quantity of damaged items.
    def quantity_damaged(self):
        return self._quantity_damaged

    @property
    # Return the damage description.
    def assessment(self):
        return self._assessment

    @property
    # Return the current replacement status.
    def replacement_status(self):
        return self._replacement_status

    @property
    # Return the date the damage was resolved.
    def resolution_date(self):
        return self._resolution_date

    # Change the status to Replaced and set the resolution date.
    def mark_replaced(self, today=None):
        if self._replacement_status == self.REPLACED:
            raise ValueError("This damage record is already resolved.")
        self._replacement_status = self.REPLACED
        self._resolution_date = today or date.today()

    @classmethod
    # Create a DamageRecord object using a database row.
    def from_row(cls, row):
        return cls(row["DamageRecordID"], row["BorrowingDetailID"], row["QuantityDamaged"],
                   row["DamageAssessment"], row["ReplacementStatus"], row["ResolutionDate"])
