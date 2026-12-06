# Laboratory Asset and Inventory System
## CS 26 Exam 3 – Technical Documentation (OOP, SQLite, and PyQt)

## 1. Project Information

| Item | Details |
|---|---|
| Project title | Laboratory Asset and Inventory System |
| Students | Quiñones, Jhaenshaen; Romano, Patricia Blanch M. |
| Course / section | CS 26 – Software Development Fundamentals (3573) |
| Examination | Exam 3 (Weeks 6–7): Technical Documentation |
| Submission date | December 01, 2026 |
| Python version | 3.15.2 |
| PyQt version | 5.15.11 |
| SQLite version | 3.53.1 |

---

## 2. System Overview and Objectives

### 2.1 Problem and Users

Recording laboratory items and transactions manually can be challenging, as it may result in errors, unclear information, and misplaced records. These issues can create difficulties for students and laboratory personnel in managing borrowing transactions and monitoring inventory. For instance, manually recording borrowed and returned items may lead to inaccurate stock counts, making it difficult to determine which items are available or currently borrowed. Additionally, keeping track of student information, borrowing dates, and return schedules through handwritten records can be time-consuming and may cause important details to be overlooked.

To address these problems, the Laboratory Asset and Inventory System provides an organized way to manage laboratory records and transactions. Instead of relying on handwritten records, the system stores information in a database, allowing laboratory personnel to register students, manage laboratory items, record borrowing and returning transactions, and monitor item availability. It also helps track damaged items and their replacement status. The system is primarily intended for laboratory staff responsible for managing inventory and processing transactions, while students are the individuals whose borrowing activities are recorded. Through this system, laboratory records can be maintained more efficiently, accurately, and conveniently.
  
### 2.2 Purpose and Objectives

**Purpose**

The purpose of this project is to develop a Laboratory Asset and Inventory System specifically designed for a biology laboratory to help laboratory staff manage laboratory items and borrowing transactions more efficiently. It aims to replace manual recordkeeping with an organized digital system that stores student information, inventory records, borrowing and returning transactions, and damaged item records related to biology laboratory equipment and supplies. It also incorporates CRUD (Create, Read, Update, and Delete) operations, allowing staff to easily add, view, modify, and remove records when necessary. Through the use of Python, SQLite, and PyQt5, the system provides a user-friendly interface while keeping records organized, accessible, and easier to manage.

**Objectives**

1. To develop a system that uses an SQLite database to store and manage student, staff, laboratory item, borrowing, returning, and damage records.
2. To allow laboratory staff to digitally record and manage laboratory inventory, borrowing, returning, and damaged item transactions.
3. To implement CRUD (Create, Read, Update, and Delete) operations for managing system records.
4. To apply object-oriented programming principles in developing the system and organize its data and operations through a graphical user interface.
### 2.3 Input–Process–Output

| Input | Process | Output |
|---|---|---|
| Staff login credentials | Validate staff ID and password to allow system access. | Successful login or an error message. |
| Student information | Validate and save new student records or retrieve existing student records. | Saved student information displayed in the system. |
| Laboratory item details | Validate item information and save new inventory records. | Updated inventory list with item details and quantities. |
| Borrowing details (student, item, quantity, and duration) | Check item availability, record the borrowing transaction, and update the available quantity. | Saved borrowing record and updated inventory quantity. |
| Return details | Process the returned item, update its borrowing status and available quantity, and record any reported damage. | Updated borrowing records and available inventory quantity. |
| Damage details | Save damage information and update its replacement status when resolved. | Updated damaged item records and replacement status. |

### 2.4 Key Features

**Completed features:**

- **Staff Login and Registration** – Allows staff members to log in using their credentials and register new staff accounts.
- **Student Search and Registration** – Allows staff to search for existing student records using their student ID or name and register new students when necessary.
- **Inventory Management** – Allows staff to add laboratory items, assign categories, and monitor available item quantities.
- **Item Borrowing** – Allows staff to select a student and laboratory item, specify the quantity and borrowing duration, and record the transaction.
- **Item Returning** – Allows staff to process returned items and update borrowing records and inventory quantities.
- **Damage Management** – Records damaged items reported during returns and allows staff to update their replacement status.
- **Record Monitoring** – Displays borrowing, inventory, and damaged item records through tables.
- **Input Validation and Notifications** – Checks user inputs and displays appropriate error, warning, and confirmation messages.

**Planned enhancements (not yet implemented):**

- Supporting multiple laboratory items in a single borrowing transaction.
- Improving search functionality to make inventory, borrowing, and damage records easier to find.
- Improving the graphical user interface with a more visually appealing design and additional user-friendly elements.
- Providing filters to organize records by date, category, borrowing status, or replacement status.

---

## 3. Functional Requirements and Workflow

### 3.1 Functional Requirements

| ID | Requirement |
|---|---|
| FR1 | The system shall allow staff to log in using their staff ID and password. |
| FR2 | The system shall allow new staff members to register an account. |
| FR3 | The system shall allow staff to log out and return to the login screen. |
| FR4 | The system shall allow staff to search for existing student records using a student ID or name. |
| FR5 | The system shall allow staff to register new student records using their school-issued student ID and personal information. |
| FR6 | The system shall allow staff to add laboratory items and provide their names, categories, quantities, and units. |
| FR7 | The system shall display inventory records, including item details and available quantities. |
| FR8 | The system shall allow staff to record item borrowing by selecting a student and an available item and entering the quantity and borrowing duration. |
| FR9 | The system shall check item availability and update the available quantity after a successful borrowing transaction. |
| FR10 | The system shall allow staff to record returned items and update their borrowing status and available quantities. |
| FR11 | The system shall record damaged items reported during the return process. |
| FR12 | The system shall allow staff to update the replacement status of damaged items. |
| FR13 | The system shall display borrowing, inventory, and damage records for monitoring. |
| FR14 | The system shall validate user inputs and display appropriate error or confirmation messages. |
| FR15 | The system shall save records in the database so that information remains available after closing and reopening the application. |
| FR16 | The system shall allow staff to update existing student records through the Student ID Search feature. |
| FR17 | The system shall allow staff to delete selected student records when they are not linked to existing transactions. |
| FR18 | The system shall allow staff to update selected borrowing records, including their expected return dates. |
| FR19 | The system shall allow staff to delete selected borrowing records when they have no associated return records. |
| FR20 | The system shall allow staff to update laboratory item information, such as the item name, category, and unit. |
| FR21 | The system shall allow staff to delete selected laboratory inventory records when permitted by database relationships. |
| FR22 | The system shall allow staff to update damage records, including the quantity damaged and damage assessment. |
| FR23 | The system shall allow staff to delete selected damage records that are still pending replacement. |
| FR24 | The system shall display confirmation messages before deleting records and success messages after completing update or delete operations. |

### 3.2 Workflow of One Complete Transaction

**A. Borrowing an Item**

1. The staff member logs in to the system using their staff ID and password.
2. The staff member opens the **Borrow / Return** tab and clicks **Search Student ID**.
3. The staff member searches for and selects an existing student or registers a new student if no record is found.
4. The staff member selects or enters the laboratory item to be borrowed.
5. The staff member enters the borrowing quantity and duration in days.
6. The staff member clicks **Confirm Borrow**.
7. The system validates the information and checks whether the requested quantity is available.
8. If the transaction is valid, the system records the borrowing details and updates the available item quantity.
9. If the input is invalid or the item is unavailable, the system displays an error message.

**B. Returning an Item**

1. The staff member selects the borrowing record from the **Borrowing Records** table.
2. The staff member clicks **Return Selected Borrowing**.
3. The system checks whether the selected borrowing record is still marked as Borrowed.
4. The staff member enters the number of damaged items, if any.
5. If there are damaged items, the staff member provides a description of the damage.
6. The system processes the return, updates the borrowing status and available item quantity, and creates a damage record when necessary.
7. The system saves the updated records, refreshes the tables, and displays a confirmation message.

**C. Updating and Deleting Records**

1. The staff member opens the appropriate section, such as **Borrow / Return**, **Damage**, or **Inventory**.
2. The staff member selects the record they want to modify or remove from the displayed table.
3. To modify a record, the staff member clicks the **Update** button.
4. The system opens an editing form containing the selected record's existing information.
5. The staff member changes the necessary information and saves the changes.
6. The system validates the updated information, saves the changes to the database, refreshes the table, and displays a success message.
7. To remove a record, the staff member selects it and clicks the **Delete** button.
8. The system displays a confirmation prompt before proceeding with the deletion.
9. If confirmed, the system checks whether the record can be deleted based on existing database relationships.
10. If the deletion is successful, the system removes the record from the database, refreshes the table, and displays a confirmation message. Otherwise, it displays an appropriate error message.
---

## 4. OOP Design

### 4.1 Classes, Attributes, and Methods

The models.py file serves as the OOP layer of the Laboratory Asset and Inventory System and contains nine classes that represent its main entities.
The models.py file serves as the OOP layer of the Laboratory Asset and Inventory System and contains nine classes that represent its main entities. It also includes four helper functions, clean_text, clean_email, clean_whole_number, and clean_date, which validate data before it is assigned to an object. If a value does not meet the required conditions, a ValueError is raised to prevent invalid data from being accepted. The three tables below present the class relationships, class responsibilities, attributes and methods, and data validation functions.

The table below describes the relationships between the classes and their roles within the Laboratory Asset and Inventory system.

| Classes | Relationship | Description |
|---|---|---|
| Person, Student, and LabStaff | Inheritance | Student and LabStaff inherit common attributes and methods from Person. |
| Borrowing and BorrowingDetail | Composition | A borrowing transaction contains one or more borrowing details. |
| Category and LabItem | Association | A laboratory item is assigned to a category through its category ID. |
| BorrowingDetail and ReturnRecord | Association | A return record identifies the borrowed item through its borrowing detail ID. |
| BorrowingDetail and DamageRecord | Association | A damage record identifies the borrowed item through its borrowing detail ID. |

The table below presents the nine classes, their responsibilities, important attributes, and methods.

| Class | Responsibility | Key Attributes | Methods |
|-------|----------------|----------------|---------|
| Person | A person in the system with basic information such as ID, full name, and email. | _id, full_name, _email | get_role(), display_info() |
| Student | A student who can borrow laboratory items. | _program | get_role(), display_info(), from_row() |
| LabStaff | 	A laboratory staff member who logs in and processes transactions. | _password_hash | hash_password(), create(), check_password(), get_role(), from_row() |
| Category | A category used to classify laboratory items. | _category_id, _name | from_row() |
| LabItem | A laboratory item with its category, name, quantity, and unit. | _item_id, _category_id, _name, _total_quantity, _quantity_available, _unit | reduce_stock(), restore_stock(), from_row() |
| BorrowingDetail | A record of an item included in a borrowing transaction, including its quantity and condition before borrowing. | _detail_id, _borrowing_id, _item_id, _quantity_borrowed, _condition_before | from_row() |
| ReturnRecord | A record of returned items, including the return date, quantity, status, and remarks. | _return_id, _detail_id, _staff_id, _return_date, _quantity_returned, _status, _remarks | from_row() |
| DamageRecord | A record of damaged borrowed items and their replacement progress. | _damage_id, _detail_id, _quantity_damaged, _assessment, _replacement_status, _resolution_date | mark_replaced(), from_row() |

The table below presents the four helper functions that validate values before they are assigned to objects in the Laboratory Asset and Inventory System.

| Helper Function | Description |
|---|---|
| `clean_text()` | Removes extra spaces and checks whether a text value is empty. |
| `clean_email()` | Checks whether an email address follows the required format. |
| `clean_whole_number()` | Ensures that a value is a whole number and meets the specified minimum. |
| `clean_date()` | Checks whether a date follows the YYYY-MM-DD format. |

### 4.2 Objects and Constructors

An object is an instance of a class that contains its own data and can use the methods defined in that class. In Laboratory and Inventory system, objects are created from classes such as Student, LabStaff, LabItem, and Borrowing.

Each class uses a constructor, defined through the __init__() method, to initialize its attributes when an object is created. The following code shows the constructor of the Student class:

class Student(Person):

    def __init__(self, student_id, full_name, email, program):
        super().__init__(student_id, full_name, email)
        self._program = clean_text(program, "Program")

The constructor initializes the student's information, including the program. It also calls the parent constructor using super().__init__() to initialize the student's ID, full name, and email inherited from the Person class.

### 4.3 Encapsulation

Encapsulation is implemented by grouping attributes and methods within a class and controlling how its data is accessed or modified. In the system, attributes use an underscore prefix to indicate that they are intended for internal use.

The LabItem class applies this principle by controlling changes to the available quantity through specific methods:

def quantity_available(self):
        return self._quantity_available

    def reduce_stock(self, quantity):
        quantity = clean_whole_number(quantity, "Quantity", 1)
        if quantity > self._quantity_available:
            raise ValueError(f"Not enough stock. Only {self._quantity_available} available.")
        self._quantity_available -= quantity

The quantity_available property allows the value to be accessed but does not provide a setter for direct modification. Instead, the reduce_stock() method checks the requested quantity before updating the available stock. The restore_stock() method also validates the quantity before increasing the available stock. This approach helps prevent invalid stock changes and maintains the accuracy of inventory quantities.

### 4.4 Inheritance

Inheritance allows a class to reuse attributes and methods from another class. In the system, Student and LabStaff inherit from the Person class.

The following code shows how the Student class inherits from Person:

class Student(Person):

    def __init__(self, student_id, full_name, email, program):
        super().__init__(student_id, full_name, email)
        self._program = clean_text(program, "Program")

The super() function calls the constructor of the parent class, allowing Student to reuse the common attributes for ID, full name, and email. The class also has its own additional attribute, _program. The LabStaff class follows the same inheritance structure but includes a password hash for staff authentication. This reduces repeated code and allows both classes to share common information while maintaining their own specific attributes and methods.

### 4.5 Polymorphism

Polymorphism is demonstrated through method overriding in the Student and LabStaff classes. Both classes implement the same `get_role()` method but return different values.

**Student class:**

    def get_role(self):
        return "Student"

**LabStaff class:**

    def get_role(self):
        return "Laboratory Staff"

Although both classes use the same method name, the returned value depends on the object calling the method. The Student class also overrides the `display_info()` method to include the student's program. This allows inherited methods to provide class-specific information while maintaining a common method structure.

### 4.6 How the Classes Work Together

The nine classes in the system work together to represent and manage the different activities of the laboratory inventory. Each class has a specific responsibility and contributes to the overall borrowing, returning, and inventory management processes.

The Person class serves as the parent class of Student and LabStaff. Both subclasses inherit common attributes such as ID, full name, and email. The Student class represents students who borrow laboratory equipment, while the LabStaff class represents staff members responsible for managing laboratory transactions. The Category class organizes laboratory items according to their classifications. Each LabItem is assigned to a category through its category ID and stores information such as its name, total quantity, and available quantity. Its methods, such as reduce_stock() and restore_stock(), help manage the available inventory.

During a borrowing transaction, the Borrowing class stores the transaction information, including the student ID, staff ID, borrowing date, expected return date, and borrowing details. The BorrowingDetail class records the specific items and quantities included in the transaction. The Borrowing class contains a list of BorrowingDetail objects to represent the items included in a borrowing transaction. When laboratory items are returned, the ReturnRecord class stores the return information, including the return date, quantity returned, item status, and remarks. If an item is damaged, the DamageRecord class records the damaged quantity, assessment, replacement status, and resolution date. These records help monitor the condition of borrowed laboratory items.

Through these classes, the system organizes student and staff information, categorizes laboratory equipment, monitors inventory quantities, and records borrowing, returning, and damage information. The model classes define the data and operations, while the service and database layers handle the complete transaction processing and data storage.

---

## 5. SQLite Database Design

### 5.1 Database File, Tables, and Relationships
The Laboratory Asset and Inventory System uses SQLite as its database management system to store and organize laboratory records. The database file is named laboratory_asset_and_inventory.db. It is created and accessed through Python's built-in sqlite3 module. The database structure is defined in the SCHEMA variable in database.py, which contains eight CREATE TABLE IF NOT EXISTS statements. This statement ensures that the tables are created only when they do not already exist. The database consists of eight tables: student, laboratory_staff, category, laboratory_items, borrowing, borrowing_detail, return_record, and damage_item. Each table stores information related to a specific part of the system.

Table below presents the purpose, columns, and data types of each database table.

| Table | Columns and Data Types | Purpose |
|---|---|---|
| `student` | `StudentID` (INTEGER), `StudentFullName` (TEXT), `StudentEmail` (TEXT), `Program` (TEXT) | Stores student information. |
| `laboratory_staff` | `StaffID` (INTEGER), `StaffName` (TEXT), `StaffEmail` (TEXT), `PasswordHash` (TEXT) | Stores laboratory staff information and password hashes. |
| `category` | `CategoryID` (TEXT), `CategoryName` (TEXT) | Stores laboratory item categories. |
| `laboratory_items` | `ItemID` (INTEGER), `CategoryID` (TEXT), `ItemName` (TEXT), `TotalQuantity` (INTEGER), `QuantityAvailable` (INTEGER), `UnitType` (TEXT) | Stores laboratory item information and available quantities. |
| `borrowing` | `BorrowingID` (INTEGER), `StudentID` (INTEGER), `StaffID` (INTEGER), `BorrowDate` (TEXT), `ExpectedReturnDate` (TEXT) | Stores borrowing transaction information. |
| `borrowing_detail` | `BorrowingDetailID` (INTEGER), `BorrowingID` (INTEGER), `ItemID` (INTEGER), `QuantityBorrowed` (INTEGER), `ItemConditionBefore` (TEXT) | Records the items and quantities included in each borrowing transaction. |
| `return_record` | `ReturnID` (INTEGER), `BorrowingDetailID` (INTEGER), `StaffID` (INTEGER), `ReturnDate` (TEXT), `QuantityReturned` (INTEGER), `ReturnStatus` (TEXT), `Remarks` (TEXT) | Stores information about returned laboratory items. |
| `damage_item` | `DamageRecordID` (INTEGER), `BorrowingDetailID` (INTEGER), `QuantityDamaged` (INTEGER), `DamageAssessment` (TEXT), `ReplacementStatus` (TEXT), `ResolutionDate` (TEXT) | Records damaged items and their replacement information. |

The database also applies several constraints to maintain data accuracy and consistency. The NOT NULL constraint ensures that required fields contain values, while UNIQUE prevents duplicate values in selected columns, such as student emails, staff emails, and category names. The CHECK constraint validates values, including nonnegative inventory quantities, positive borrowing quantities, and valid replacement statuses. The foreign key relationships also use ON UPDATE CASCADE and ON DELETE RESTRICT. These rules allow referenced key changes to be reflected in related records while preventing the deletion of records that are still being referenced. In addition, the database enables foreign key enforcement through PRAGMA foreign_keys = ON.

### 5.2 CRUD Operations and Transactions

The Create, Read, Update, and Delete operations allow the system to manage records stored in the SQLite database. In the Database class, the execute(), query_all(), and query_one() methods provide the basic functions for executing SQL statements and retrieving records.

The following SQL statements illustrate how the four CRUD (Create, Read, Update, and Delete) operations can be performed using parameterized queries.

**CREATE**

The Create operation inserts new records into the database. The INSERT INTO statement is used to add information to a selected table.

    def add_student(self, student_id, full_name, email, program):
        student = Student(student_id, full_name, email, program)        
        self.db.execute(
            "INSERT INTO student (StudentID, StudentFullName, StudentEmail, Program) "
            "VALUES (?, ?, ?, ?)",
            (student.id, student.full_name, student.email, student.program))
        return student

The question marks serve as placeholders for values supplied separately through the parameters. This approach helps prevent SQL injection and ensures that values are passed safely to the database.

**READ**

The Read operation retrieves existing records from the database. The query_all() method retrieves multiple records, while query_one() retrieves a single record.

  def get_student(self, student_id):
        row = self.db.query_one("SELECT * FROM student WHERE StudentID = ?", (student_id,))
        return Student.from_row(row) if row else None

    def list_students(self):
        rows = self.db.query_all("SELECT * FROM student ORDER BY StudentFullName")
        return [Student.from_row(r) for r in rows]

These methods allow the system to display stored information without directly accessing the database connection from other parts of the application.

**UPDATE**

The Update operation modifies existing records. The UPDATE statement changes selected information based on a specified condition.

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

This statement updates the available quantity of a laboratory item identified by its item ID.

**DELETE**

The Delete operation removes records from a selected table using the DELETE FROM statement.

def delete_student(self, student_id):
        cursor = self.db.execute("DELETE FROM student WHERE StudentID = ?", (student_id,))
        if cursor.rowcount == 0:
            raise ValueError("Student ID not found.")

The database's foreign key constraints prevent the deletion of a student record if it is still referenced by a borrowing transaction.

The database also provides a transaction() method that groups multiple database operations into a single transaction. This is important when an operation involves several related changes that should either all be saved or all be cancelled. For instance, processing a borrowing transaction may require inserting a borrowing record, inserting its borrowing details, and updating the available quantity of laboratory items. These changes can be grouped within one transaction to maintain database consistency.

The system implements transaction management through the transaction() method, which uses the @contextmanager decorator from Python's contextlib module. This method manages a group of database operations as a single transaction. It first checks whether another transaction is already in progress. If one exists, a DatabaseError is raised to prevent overlapping transactions. Otherwise, the transaction is marked as active through the _in_transaction variable.

    @contextmanager
    def transaction(self):
        if self._in_transaction:
            raise DatabaseError("A transaction is already in progress.")
        self._in_transaction = True
        try:
            yield self
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise
        finally:
            self._in_transaction = False

The yield self statement allows database operations to be performed within the transaction. After the operations are completed, the method commits the changes if no exception occurs. If an exception is encountered, the transaction is rolled back and the exception is raised again. Finally, the finally block resets the transaction status, allowing another transaction to be started. This implementation helps maintain database consistency by ensuring that related operations are handled within a controlled transaction.

### 5.3 Connection Management, Commit, Rollback, and Errors

The Database class manages the connection between the Python application and the SQLite database. During initialization, the __init__() method establishes the connection using sqlite3.connect(). It also sets sqlite3.Row as the row factory, allowing retrieved records to be accessed using their column names.

The connection is established through the following statement:

self._conn = sqlite3.connect(path)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA foreign_keys = ON")

The close() method is responsible for closing the database connection when it is no longer needed. This helps ensure that database resources are properly released.

The transaction() method manages database transactions by ensuring that related operations are completed consistently. It commits the changes when all operations execute successfully. If an exception occurs, it performs a rollback to cancel the uncommitted changes and then re-raises the exception. The method also prevents nested transactions by checking whether another transaction is already in progress.

  @contextmanager
    def transaction(self):
        if self._in_transaction:
            raise DatabaseError("A transaction is already in progress.")
        self._in_transaction = True
        try:
            yield self
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise
        finally:
            self._in_transaction = False

The commit() method permanently saves changes made during database operations. During database initialization, the schema changes are committed after the tables are created. The execute() method also commits successful operations when they are performed outside an active transaction.

On the other hand, the rollback() method cancels uncommitted database changes when an operation fails. Within the execute() method, rollback is performed when an SQLite error occurs outside an active transaction. During an active transaction, the transaction() method handles the rollback if an exception occurs.

The system defines a custom DatabaseError exception to handle database-related errors. The execute(), query_all(), and query_one() methods use try-except blocks to catch SQLite errors and raise the custom exception.

The _friendly_message() method provides clearer error messages for common database constraint violations, including:

UNIQUE constraint: Prevents duplicate values in fields that require unique entries.

FOREIGN KEY constraint: Prevents invalid references or deletion of records that are still being used.

CHECK constraint: Prevents values that do not meet the database's defined conditions.

NOT NULL constraint: Prevents required fields from being left empty.

These error-handling methods help identify database problems and provide understandable messages instead of displaying only raw SQLite error descriptions.

Overall, the SQLite database design provides an organized structure for storing laboratory records and maintaining relationships between them. Through parameterized SQL statements, transaction management, connection handling, and error handling, the database supports the system's inventory and borrowing operations while helping maintain data consistency.

---

## 6. PyQt GUI Design and Integration

### 6.1 Screens and Their Purpose

The system uses a graphical user interface developed with PyQt5 to make laboratory records and transactions easier to manage. It provides different screens and forms for staff access, student registration, borrowing and returning items, damage monitoring, and inventory management. It also includes record management features that allow staff to update and delete selected records.

| Screen / Form | Purpose | Main Controls |
| :--- | :--- | :--- |
| Login | Allows laboratory staff to access the system using their credentials. | `QLineEdit`, `QPushButton`, `QFormLayout` |
| Staff Registration | Allows new staff members to create an account. | `QLineEdit`, `QPushButton`, `QFormLayout` |
| Student Search and Registration | Allows staff to find existing students or register new student records. | `QLineEdit`, `QPushButton`, `QTableWidget` |
| Student Record Management | Allows staff to update or delete selected student records. | `QLineEdit`, `QPushButton`, `QMessageBox` |
| Borrow / Return | Allows staff to record item borrowing, process returned items, and manage borrowing records. | `QComboBox`, `QSpinBox`, `QPushButton`, `QTableWidget` |
| Borrowing Record Management | Allows staff to update borrowing information, such as expected return dates, or delete eligible borrowing records. | `QDateEdit`, `QPushButton`, `QMessageBox` |
| Damage | Displays damaged item records and allows staff to mark items as replaced, update damage information, or delete eligible records. | `QTableWidget`, `QPushButton`, `QMessageBox` |
| Inventory | Allows staff to add laboratory items, view inventory records, and update or delete selected items. | `QLineEdit`, `QComboBox`, `QSpinBox`, `QPushButton`, `QTableWidget` |

### 6.2 Layout, Controls, Signals and Slots

The interface uses PyQt5 layout classes to organize its widgets. `QVBoxLayout` arranges components vertically, while `QFormLayout` organizes labels and input fields. `QHBoxLayout` is used to arrange buttons horizontally. Tables are used to display records, while input fields, combo boxes, and other controls allow staff to enter and manage information.

Buttons are connected to specific functions through signals and slots, allowing the system to respond to user actions.

For example, the login button is connected to the `try_login()` function:

```python
login.clicked.connect(self.try_login)
```
Similarly, the Update and Delete buttons are connected to their respective functions to process changes to selected records.

### 6.3 Input Validation and Feedback

The system validates user inputs before processing transactions and record management operations. For example, it checks staff login credentials, verifies that passwords match during registration, and checks item availability before allowing a borrowing transaction.

For record updates, the system displays editing forms containing the selected record's existing information. It validates the entered changes before saving them to the database.

For deletion operations, the system displays a confirmation prompt before removing a selected record. It also checks whether the record can be deleted based on existing database relationships.

The system uses `QMessageBox` to display error, warning, confirmation, and success messages so users know whether an operation was successful or requires correction.

### 6.4 Event Flow

The system follows an event-driven approach in which user actions trigger specific functions through PyQt5 signals and slots. These functions handle user input, communicate with the application service, and update the interface based on the results of each operation.

The following are examples of how the interface responds to user actions:

- **Login:** The login button triggers the `try_login()` function to validate staff credentials.
- **Borrowing:** The Confirm Borrow button triggers `on_borrow()` to process the borrowing request and refresh the borrowing and inventory tables.
- **Returning:** The Return Selected Borrowing button processes the selected return transaction and updates the related records.
- **Updating:** The Update button opens an editing form containing the selected record's existing information. After saving, the corresponding database record and GUI table are updated.
- **Deleting:** The Delete button displays a confirmation prompt before requesting the removal of the selected record.

Through these event connections, the GUI communicates with the application service to perform database operations and display updated information to the user.
---

## 7. Implemented Functions   

The major functions of the Laboratory Asset and Inventory System are presented in this section, along with an explanation of how the classes, the SQLite database, and the PyQt5 graphical user interface (GUI) work together.

### Major System Functions

| Function / method | Class | Purpose |
|---|---|---|
| `main()` | — (`main.py`) | Starts the program, creates the database and service, loads the sample data on the first run, and keeps showing the login window until the staff exits. |
| `__init__()` | `Database` | Connects to the SQLite file, turns on foreign keys, and creates all tables using the `SCHEMA`. |
| `execute()` | `Database` | Runs SQL commands that add, update, or delete records and saves the changes. |
| `query_one()` / `query_all()` | `Database` | Retrieves one record or a list of records from the database. |
| `transaction()` | `Database` | Groups several SQL commands so that they are saved together, or cancelled (rolled back) if one of them fails. |
| `_friendly_message()` | `Database` | Converts technical SQLite errors into simpler messages that the staff can understand. |
| `hash_password()` | `LabStaff` | Checks that the password has at least 6 characters and converts it into a salted PBKDF2 hash so that the plain password is never stored. |
| `check_password()` | `LabStaff` | Compares the entered password with the saved hash during login. |
| `get_role()` / `display_info()` | `Person`, `Student`, `LabStaff` | Returns the role and details of a person. The child classes override these methods (polymorphism). |
| `reduce_stock()` | `LabItem` | Subtracts the borrowed quantity from the available stock and raises an error if there is not enough stock. |
| `restore_stock()` | `LabItem` | Adds returned or replaced units back to the available stock without going over the total quantity. |
| `is_overdue()` | `Borrowing` | Checks if a borrowing is not yet returned and is already past its expected return date. |
| `mark_replaced()` | `DamageRecord` | Changes the status of a damage record to "Replaced" and sets the resolution date. |
| `login()` | `LabService` | Finds the staff using the staff ID and checks the password. Returns the `LabStaff` object if correct, otherwise `None`. |
| `add_staff()` | `LabService` | Validates and saves a new staff account. |
| `add_student()` | `LabService` | Validates and saves a new student using the school-issued student ID. |
| `list_students()` / `get_student()` | `LabService` | Retrieves student records for searching and selecting. |
| `add_inventory_item()` | `LabService` | Validates a new laboratory item, finds or creates its category, and saves it to the inventory. |
| `get_or_create_category()` | `LabService` | Finds a category by name or creates a new one with a short ID (for example, Glassware → GLA). |
| `borrow_item()` | `LabService` | Checks the student, item, quantity, and number of days before passing the request to `borrow()`. |
| `borrow()` | `LabService` | Creates the borrowing and borrowing detail records and reduces the stock in one transaction. |
| `return_borrowing()` | `LabService` | Returns all items in a borrowing and divides the damaged quantity among its item lines. |
| `return_item()` | `LabService` | Saves the return record, puts good units back to stock, and creates a damage record if there are damaged units. |
| `is_fully_returned()` | `LabService` | Checks if every item line in a borrowing already has a return record. |
| `replace_damage()` / `replace_damaged()` | `LabService` | Marks a damage record as replaced and adds the replaced units back to stock. |
| `try_login()` | `LoginDialog` | Reads the staff ID and password from the login form and calls `LabService.login()`. |
| `create_account()` | `StaffSignupDialog` | Checks if the two passwords match and calls `LabService.add_staff()`. |
| `refresh()` / `choose_student()` / `register_student()` | `StudentPickerDialog` | Searches students by ID or name, selects a saved student, or opens a form to register a new one. |
| `on_borrow()` | `MainWindow` | Handles the "Confirm Borrow" button and records a new borrowing. |
| `on_return()` | `MainWindow` | Handles the "Return Selected Borrowing" button and asks for the number of damaged items. |
| `on_replace()` | `MainWindow` | Handles the "Mark Selected as Replaced" button in the Damage tab. |
| `on_add_item()` | `MainWindow` | Handles the "Add Item" button in the Inventory tab. |
| `refresh_all()` | `MainWindow` | Reloads the inventory, borrowing, and damage tables so they always show the latest database records. |
| `refresh_borrowings()` | `MainWindow` | Displays the borrowing records and highlights overdue records in red. |
| `logout()` | `MainWindow` | Asks for confirmation, then closes the main window and returns to the login window. |
| `fill_table()` / `make_table()` / `selected_id()` | — (helper functions in `main_window.py`) | Creates read-only tables, fills them with records, and gets the ID of the selected row. |

### How the Classes, Database, and GUI Work Together

| GUI Action | GUI Method | Service Method | Model Class / Method Used | Database Table(s) Affected |
|---|---|---|---|---|
| Log in | `LoginDialog.try_login()` | `login()` | `LabStaff.check_password()` | `laboratory_staff` (read) |
| Register staff | `StaffSignupDialog.create_account()` | `add_staff()` | `LabStaff.create()`, `hash_password()` | `laboratory_staff` |
| Register student | `StudentPickerDialog.register_student()` | `add_student()` | `Student` constructor | `student` |
| Add item | `MainWindow.on_add_item()` | `add_inventory_item()` | `Category`, `LabItem` constructors | `category`, `laboratory_items` |
| Borrow item | `MainWindow.on_borrow()` | `borrow_item()` → `borrow()` | `Borrowing`, `BorrowingDetail`, `LabItem.reduce_stock()` | `borrowing`, `borrowing_detail`, `laboratory_items` |
| Return item | `MainWindow.on_return()` | `return_borrowing()` → `return_item()` | `ReturnRecord`, `DamageRecord`, `LabItem.restore_stock()` | `return_record`, `damage_item`, `laboratory_items` |
| Replace damaged item | `MainWindow.on_replace()` | `replace_damaged()` → `replace_damage()` | `DamageRecord.mark_replaced()`, `LabItem.restore_stock()` | `damage_item`, `laboratory_items` |

### Input Validation and Error Handling

| Validation | Where It Is Checked | Message Shown to the User |
|---|---|---|
| Wrong staff ID or password | `LabService.login()` | "Incorrect staff ID or password." (the password field is cleared) |
| Staff fields left empty | `LabService.add_staff()` | "All staff fields are required." |
| Passwords do not match | `StaffSignupDialog.create_account()` | "The passwords do not match." |
| Password is too short | `LabStaff.hash_password()` | "Password must be at least 6 characters." |
| Invalid staff email | `LabService.add_staff()` | "Please enter a valid email address." |
| Duplicate staff ID or email | `LabService.add_staff()` | "This staff ID is already registered." / "This email is already registered." |
| Student ID is empty | `LabService.add_student()` | "School-issued student ID is required." |
| Student ID is not a whole number | `Person` constructor (`clean_whole_number()`) | "ID must be a whole number." |
| Student ID already exists | `StudentPickerDialog.register_student()` | Shows the existing student and asks the staff to select that record. |
| Empty name or program | `clean_text()` in `models.py` | "Full name cannot be empty." / "Program cannot be empty." |
| Invalid student email | `clean_email()` in `models.py` | "Email is not valid (example: juan@gmail.com)." |
| Duplicate student email | `LabService.add_student()` | "A student with this email already exists." |
| No student selected before borrowing | `MainWindow.on_borrow()` | "Search for and select a student before borrowing." |
| Item not found from typed text | `MainWindow.on_borrow()` | "Type an exact item name or item ID, or choose an item from the suggestions." |
| Borrowed quantity is more than the stock | `LabService.borrow_item()`, `LabItem.reduce_stock()` | "Not enough stock. Only [number] available." |
| Borrow duration out of range | Spin box (1–30) and `LabService.borrow()` | Values outside 1–30 cannot be entered; the service also rejects "Days cannot be more than 30." |
| Empty item name, category, or unit | `LabService.add_inventory_item()` | "Item name, category and unit cannot be empty." |
| Duplicate item name | `LabService.add_inventory_item()` | "This item already exists." |
| No borrowing record selected | `MainWindow.on_return()` | "Select a borrowing record first." |
| Borrowing already returned | `MainWindow.on_return()`, `LabService.return_borrowing()` | "This borrowing was already returned." |
| Damaged quantity out of range | Input dialog (0 to borrowed quantity) | Values outside the range cannot be entered. |
| No damage record selected | `MainWindow.on_replace()` | "Select a damage record first." |
| Damage record already replaced | `DamageRecord.mark_replaced()` | "This damage record is already resolved." |
| Database constraint is violated | `Database._friendly_message()` | For example: "That record already exists (a unique value is duplicated)." |

**How errors are presented to users:**

- **Warning message boxes:** The GUI catches both `ValueError` and `DatabaseError` (stored together as `ERRORS`) and shows the message in a `QMessageBox.warning` window. In the main window, the title is "Cannot continue"; in the registration forms, the title is "Cannot register". Because of this, the program does not close when a user enters wrong data.
- **Success messages:** After a successful action, the system shows a `QMessageBox.information` window (for example, "Borrowing Successful", "Return Successful", and "Replacement Successful") and a short status bar message that disappears after 6 seconds.
- **Visual indicators:** Overdue borrowing records are shown with the status "OVERDUE" and are highlighted in red in the Borrowing Records table.
- **Input restrictions:** Spin boxes and input dialogs only accept values within the allowed range, which prevents many errors before they happen.
- **Transaction rollback:** If an error happens in the middle of borrowing, returning, or replacing, `Database.transaction()` cancels all changes so the records and stock stay correct.
- **Unexpected errors:** If the program meets an unexpected problem, `main.py` prints the error details and waits for the user to press Enter before closing, which helps in debugging.

---

## 8. Testing, Debugging, and Results

| Test ID | Feature | Input / Precondition | Expected Result | Observed Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|
| TC-01 | Staff Login | Enter a valid Staff ID and password. | Main window opens. | Login accepted; main window showed the signed-in staff name and all three tabs. | Pass | Figure 8.1 |
| TC-02 | Student Registration | Register Mark Villanueva. | Student saved and listed. | Registration Successful appeared; Mark Villanueva was listed. | Pass | Figure 8.2 |
| TC-03 | Inventory Management | Add Distilled Water (Consumables, 60, liters). | Item saved and listed. | Item listed with Available 60 and Total 60. | Pass | Figure 8.3 |
| TC-04 | Borrowing Transaction | Borrow 8 Distilled Water for 1 day for Mark Villanueva. | Record saved; stock reduced. | Borrowing recorded; Available fell from 60 to 52. | Pass | Figure 8.4 |
| TC-05 | Borrowing Validation | Borrow 60 Distilled Water when only 52 are available. | Warning; nothing saved. | "Not enough stock. Only 52 available." appeared; no record saved. | Pass | Figure 8.5 |
| TC-06 | Update Student | Change Mark Villanueva Program to BS Chemistry. | Record updated. | Update Successful appeared; new program shown. | Pass | Figure 8.6 |
| TC-07 | Delete Student (No transaction) | Delete Angela Mae and confirm. | Prompt, then record removed. | Prompt shown; Delete Successful; record removed. | Pass | Figure 8.7 |
| TC-08 | Delete Student (With transaction) | Delete Mark Villanueva, who has a borrowing. | Deletion refused. | "Cannot delete" warning; record kept. | Pass | Figure 8.8 |
| TC-09 | Update Borrowing | Select Borrowing 10, click Update, and change the due date from 2026-12-07 to 2026-12-09. | Due date updated. | Update Successful appeared; the Due column showed 2026-12-09. | Pass | Figure 8.9 |
| TC-10 | Delete Borrowing | Borrow 2 Ethanol 70% for Keziah Cafe, then delete that borrowing and confirm. | Record removed; stock restored. | Delete Successful; Ethanol 70% Available returned from 48 to 50. | Pass | Figure 8.10 |
| TC-11 | Update Item | Add Graduated Cylinder 100 mL (Glassware, 15, pieces), then rename it to Graduated Cylinder 250 mL. | Item updated. | Update Successful appeared; the new name was shown in the inventory table. | Pass | Figure 8.11 |
| TC-12 | Delete Item, Unused | Delete Graduated Cylinder 250 mL and confirm. | Prompt, then item removed. | Delete Successful; the item was no longer listed. | Pass | Figure 8.12 |
| TC-13 | Delete Item, In Use | Delete Test Tube 15 mL, which has borrowing records. | Deletion refused. | "Cannot continue" warning; Test Tube 15 mL was kept. | Pass | Figure 8.13 |
| TC-14 | Return With Damage | Return Borrowing 10 with 2 damaged items. | Return saved; damage record created. | Return Successful; Damage 3 listed as Pending; Distilled Water Available rose from 52 to 58. | Pass | Figure 8.14 |
| TC-15 | Update Damage | Change the assessment of Damage 3 from "Bottle leaking" to "Bottle leaking, cap missing". | Record updated. | Update Successful appeared; the new assessment was shown. | Pass | Figure 8.15 |
| TC-16 | Replace Damaged Item | Select Damage 1 and click Mark Selected as Replaced. | Status Replaced; stock restored. | Replacement Successful; status Replaced with a resolved date; Test Tube 15 mL Available rose from 18 to 19. | Pass | Figure 8.16 |
| TC-17 | Delete Damage | Borrow 2 Ethanol 70% for Keziah Cafe, return it with 1 damaged, then delete the new Pending damage record and confirm. | Prompt, then record removed. | Delete Successful; the record was no longer listed in the Damage tab. | Pass | Figure 8.17 |
| TC-18 | Delete Returned Borrowing | Select Borrowing 10, click Delete, and confirm. | Deletion refused. | "Cannot continue" warning; Borrowing 10 was kept. | Pass | Figure 8.18 |

No significant defects were found. The tests confirmed that borrowing and returning update the stock correctly, invalid quantities are rejected, updates are saved, and deletions require confirmation and are refused for records still used by other records. The results are supported by the screenshots in the PDF (Screenshots) document.

The investigation focused on the following:

1. **Borrowing Record:** Checked whether the borrowing transaction was successfully saved in the database.
2. **Inventory Quantity:** Verified whether the available inventory quantity decreased according to the quantity borrowed and was restored when a borrowing was deleted or an item was replaced.
3. **Transaction Validation:** Checked whether the system prevented borrowing quantities that exceeded the available stock.
4. **Update Operations:** Checked whether edited student, borrowing, inventory, and damage records were saved and displayed correctly after the update.
5. **Delete Operations:** Checked whether a confirmation prompt appeared before every deletion, and whether records that are still referenced by other records (a student or item with borrowings, a returned borrowing) were protected from deletion.
6. **Database Consistency:** Compared the displayed records with the corresponding stored database information.

The verification showed that the borrowing transaction was properly recorded and the inventory quantity was updated according to the borrowed amount. The system also handled invalid borrowing quantities through its validation process. The results were supported by screenshots of the system interface and the corresponding database records. Since no defects were identified during the investigation, no corrective fixes or additional retesting were necessary. The same functionality was verified through the test cases presented in this section.

---

## 9. Conclusion and Limitations

### Conclusion

The Laboratory Asset and Inventory System was developed to make laboratory inventory management and borrowing transactions more organized and convenient. It provides staff with features for managing student and staff records, adding and monitoring laboratory items, recording borrowing and returning transactions, and tracking damaged items and their replacement status. The system also applies CRUD (Create, Read, Update, and Delete) operations, allowing staff to add, view, modify, and remove records when necessary. Through its PyQt5 graphical user interface, users can perform these tasks more easily and receive appropriate feedback when processing transactions. It uses an SQLite database to store and manage records, ensuring that information remains available even after the application is closed. Object-oriented programming principles are also applied to organize the system's classes and operations. Overall, the system helps reduce the difficulties of manual recordkeeping by keeping laboratory records organized, accessible, and easier to manage.

### Limitations

Although the system provides its main inventory and transaction functions, some aspects are still limited and may be improved in the future. These include:

- **Basic GUI Design:** The graphical user interface has a simple and functional design but lacks visual elements and a more polished appearance that could make the system more engaging and user-friendly.
- **Limited Search Functionality:** The system has limited search capabilities, making it difficult to quickly find specific inventory, borrowing, or damage records, especially when the number of records increases.
- **Single-Item Borrowing:** The system only allows one laboratory item to be recorded per borrowing transaction.
- **Limited Record Management:** Additional tools for managing and reviewing records may still be added to improve the system.
- **Limited to Biology Laboratory Use:** The system is specifically designed for biology laboratory equipment and supplies and may not fully support the requirements of other laboratory types.
- **Single-Laboratory Management:** The system is intended for only one laboratory and does not support managing inventory and transactions across multiple laboratory locations.

These limitations may be addressed in future improvements to make the system more complete, visually appealing, and efficient.



