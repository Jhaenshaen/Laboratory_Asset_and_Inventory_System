
# Exam 2: Python Program Technical Documentation

## Laboratory Asset and Inventory System (Python)

**Authors:** Quiñones, Jhaenshaen; Romano, Patricia Blanch M. 

**Course:** CS 26 – Software Development Fundamentals

---

## A. Program Title and Overview

**Program name:** Laboratory Asset and Inventory System

The Laboratory Asset and Inventory System is a console-based Python prototype that helps laboratory staff track laboratory equipment and supplies, together with the daily borrowing and returning of these items in a single Biology Laboratory room. It is intended for laboratory staff, who use it to replace manual paper records with a single organized and saved record.

To use the program, a staff member first logs in. The staff member can then register students and laboratory items, record borrowing transactions, and process returns, including any damaged items. The program automatically updates the available quantity of an item whenever it is borrowed, returned, or replaced after damage. All records are saved to a JSON file, so the data is still available the next time the program is run.

## B. Problem Description

Recording Laboratory items and transactions manually can be challenging, as it may result in errors, unclear information, and misplaced records. These issues can create difficulties for students and laboratory personnel in managing borrowing transactions and monitoring inventory. For that reason, this program replaces the manual record with one organized, saved record.

**Inputs:** staff ID and password; student name, email, and program; item name, category, quantity, and unit; student ID, item ID, quantity, and number of days for a borrowing; borrowing ID, number of damaged units, and a damage description for a return.

**Processing:** checks the login, validates every input, checks that enough stock exists, computes the expected return date, updates the available quantity, creates damage records, flags overdue borrowings, and saves the data.

**Outputs:** tables of students, inventory, borrowings, damaged items, and staff; confirmation or error messages; and the saved file `laboratory_asset_and_inventory.json`.

## C. Program Objectives

1. To restrict access to registered laboratory staff by requiring a valid staff ID and password before the menu can be used, and by asking again after every wrong entry.
2. To maintain accurate student and laboratory item records by validating every entry, rejecting empty fields, invalid email addresses, duplicate records, and item quantities below 1.
3. To record borrowing transactions correctly by subtracting the borrowed quantity from the item’s available stock and rejecting any request that exceeds the available quantity.
4. To process returns and track damaged items by restoring the returned units to stock, creating a damage record for each damaged unit, and adding those units back to stock only after they are marked as replaced.
5. To preserve records between runs by saving all data to a JSON file and reloading it at startup, while handling a missing or unreadable file without crashing.

## D. Program Requirements and Features

**Implemented features**

| Feature | Description |
|---|---|
| Staff login | A valid staff ID and password are required; a wrong entry shows a message and asks again |
| Students | View all students; register a student |
| Inventory | View all items; add an item |
| Borrowing | Borrow an item for 1–30 days; view all borrowings with an OVERDUE flag |
| Returning | Return a borrowing and record how many units are damaged |
| Damages | View damage records; mark a damage as replaced |
| Staff | View the list of laboratory staff |
| Persistence | Records are saved to and loaded from `laboratory_asset_and_inventory.json` |

**Planned enhancements (not yet implemented)**

- Tracing which staff member handled each transaction, by showing the staff member on the borrowing list and recording who processed each return
- Allowing several items in one borrowing transaction
- Using each student’s university school ID as the student ID, entered by the staff during registration or the transaction, instead of an automatically generated ID
- Letting users select categories, units, students, and items from a list instead of typing them
- Validating each input immediately as it is entered and prompting the user right away when a value is invalid (such as an invalid student ID), rather than waiting until all fields are filled out
- Editing and deleting student, item, and borrowing records
- Keeping a backup copy of the data file before it is overwritten, so that records are not lost when the file cannot be read
- Partial returns and a separate return record for each return
- Storing staff passwords in a safer way (hashed) and managing staff accounts
- Developing a graphical user interface (GUI) to make recording borrowing transactions faster and easier

**Assumptions and limitations**

- The program is designed for one Biology Laboratory only.
- The staff ID is saved with each borrowing but is not shown on the borrowing list, and the staff member who processes a return is not recorded.
- Each borrowing can contain only one item type.
- Student IDs are generated automatically by the program instead of using the student’s university school ID.
- Categories, units, and items must be typed instead of selected from a list, which allows typing mistakes.
- Records cannot be edited or deleted from the menu.
- A return covers the whole borrowed quantity (some of which may be damaged), so partial returns and separate return records are not supported.
- The staff list is written inside the program code, and the passwords are stored as plain text, which is not secure.
- The program uses a text-based menu in the console and has no graphical user interface (GUI).

## E. Program Structure and Modules

```
lab_system/
├── Main.py                                           # menu and user interaction
├── Laboratory_Asset_and_Inventory.py                 # data, rules, and file handling
└── laboratory_asset_and_inventory.json               # saved records (created automatically)
```

| File | Purpose |
|---|---|
| `Main.py` | Shows the menu and screens, asks the user for input, prints tables and messages, and calls the functions from the other module. |
| `Laboratory_Asset_and_Inventory.py` | Holds the staff list, the login check, the functions that add, borrow, return, and replace, the validation rules, and the functions that load and save the file. It does not use `input()` or menus. |
| `laboratory_asset_and_inventory.json` | The saved data file in JSON format. It is created by the program the first time it runs. |

**How the modules work together:** `Main.py` imports the functions it needs from `Laboratory_Asset_and_Inventory.py` and uses them for every action. This separates the user interface (`Main.py`) from the program logic and storage.

```python
from Laboratory_Asset_and_Inventory import (
    STAFF_LIST, check_login, load_data, save_data, find_by_id, is_overdue,
    add_student, add_item, borrow_item, return_item, replace_damaged,
)
```

For example, `screen_borrow()` in `Main.py` collects the student ID, item ID, quantity, and days from the user, then calls `borrow_item()` from the other module to apply the rules and update the stock.

## F. Data Structures

**List – a collection of many records**

Lists are used to store multiple records of students, inventory items, borrowings, and damaged items. They allow the program to add new data and manage multiple records easily, because a list can grow as more students, items, and transactions are recorded. They also keep the records in the order they were entered.

```python
def empty_data():
    return {"students": [], "inventory": [], "borrowings": [], "damages": []}
```

In this function, each of the four tables is an empty list. Records are added later with append(), for example data["borrowings"].append(record). The staff members are also kept in a list called STAFF_LIST.

**Tuple – fixed values that should not change**

Tuples are used for table headers and for returning multiple values from a function. Since their values cannot be changed, they help keep the table structure consistent.

```python
show_table(("ID", "Item", "Category", "Available", "Total", "Unit"), rows)
```

The column headings of each table are tuples because they are fixed and are never modified. A tuple is also used when a function returns two values at once: `return_item()` returns `borrowing, damage`, and `Main.py` unpacks it with `_, damage = return_item(...)`.

**Dictionary – one record with named fields**

Dictionaries are used to organize individual records, such as student information, inventory details, and borrowing transactions. They make retrieving and updating information easier through key-value pairs, because each piece of data is found by its name (for example "email") instead of by its position.

```python
record = {"student_id": next_id(dat ["students"], "S"), "full_name": full_name,
          "email": email, "program": program}
```

This dictionary is one student record. Dictionaries also work well with the saved file, because Python’s json module can write them directly as JSON objects. The data dictionary itself holds all four tables, so the whole program uses a list of dictionaries inside a dictionary of lists.

## G. Functions

The table below lists the important functions of the program.
 
| Function Name | Parameters | Return Value | Purpose |
|---|---|---|---|
| `check_login()` | staff_id, password | Dictionary or None | Verifies the staff ID and password during login. |
| `load_data()` | path | Dictionary | Loads existing records from the JSON file. |
| `save_data()` | data, path | Boolean | Saves updated records into the JSON file. |
| `add_student()` | data, full_name, email, program | Dictionary | Validates and adds a new student record. |
| `add_item()` | data, item_name, category, quantity, unit | Dictionary | Adds a new laboratory item to the inventory. |
| `borrow_item()` | data, student_id, staff_id, item_id, quantity, days, today | Dictionary | Processes borrowing transactions and updates available stock. |
| `return_item()` | data, borrowing_id, damaged_count, remarks, today | Tuple | Processes returned items and records damaged items when necessary. |
| `replace_damaged()` | data, damage_id, today | Dictionary | Updates the replacement status and restores the replaced quantity to available stock. |
| `find_by_id()` | records, key, value | Dictionary or None | Searches for a specific record using its ID. |
| `is_overdue()` | borrowing, today | Boolean | Checks whether an item has passed its expected return date. |
 

**Excerpt 1: `add_student()`**
 
```python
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
```
 
This function adds a new student record to the system. First, it removes unnecessary spaces from the inputs and converts the email address to lowercase. Then it checks whether the full name, email, and program are valid and ensures that the email address is not already registered. If any information is invalid, it raises a `ValueError` with an error message, which the menu screen in `Main.py` displays to the user. Once all information passes validation, it generates a unique student ID, creates a student record using a dictionary, adds it to the students list, and returns the newly created record.

**Excerpt 2: `is_overdue()`**
 
```python
def is_overdue(borrowing, today=None):
    today = today or date.today()
    due_date = date.fromisoformat(borrowing["expected_return_date"])
    return borrowing["status"] == "Borrowed" and due_date < today
```
 
This function checks if a borrowed item is past its due date. It compares the expected return date with the current date and returns a Boolean value: `True` if the item is still borrowed and overdue, and `False` otherwise. The `today` parameter is optional. If it is not given, the function uses the current date, and a specific date can be passed in when testing.

## H. File Handling

- **File name and format.** The program stores its records in a file named `laboratory_asset_and_inventory.json`, which uses the JSON format. The file is kept in the same folder as the program and holds the four tables of the system: students, inventory, borrowings, and damages.
 
- **File modes.** The program opens the file in read mode (`"r"`) inside `load_data()` to load the saved records, and in write mode (`"w"`) inside `save_data()` to store the updated records. Both functions use `encoding="utf-8"` so that text is read and written correctly.
 
- **Use of `with open(...)`.** The program opens the file using a `with` statement, which closes the file automatically after it has been read or written, even if an error occurs. This prevents the file from being left open or damaged.
 
- **Missing file.** If `laboratory_asset_and_inventory.json` does not exist, `load_data()` creates an empty data set, saves it as a new file, and continues running normally. This is what happens the first time the program is run.
 
- **Unreadable or malformed file.** If the file cannot be opened, is not valid JSON, or is not in the expected format, the program prints a message and starts with empty records instead of crashing.
 
- **Failure to save.** If the file cannot be written, `save_data()` prints the message "Could not save the data file." and returns `False`.
 
- **Persistence.** The records persist between runs. The program saves the data after every add, borrow, return, and replace action, and once more when the user logs out. The saved records are then loaded again the next time the program is started.  

```python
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
```

This excerpt shows the three cases handled when loading: a missing file is created, a readable file is loaded with `json.load()`, and an unreadable or incorrectly formatted file results in a message and a fresh set of empty records.

## I. Error Handling

The program expects that users will sometimes type wrong or incomplete input and that the data file may sometimes be missing or unreadable. To handle these situations, it uses `try` and `except` blocks that catch specific exceptions and show a clear message instead of letting the program crash.
 
### Expected errors and how they are handled
 
| Error | Cause | How it is handled |
|---|---|---|
| `ValueError` in `ask_number()` | The user types letters or symbols instead of a whole number | The `except ValueError` block prints a message and asks the user again. |
| `ValueError` raised by the program's rules | Empty field, invalid email, duplicate record, unknown ID, not enough stock, or an invalid damaged quantity | The functions raise a `ValueError` with a clear message. The menu screen catches it with `except ValueError` and prints the message without changing any data. |
| `OSError` or `ValueError` in `load_data()` | The file cannot be opened, is not valid JSON, or is not a dictionary | The program prints a message and starts with empty records. |
| `OSError` in `save_data()` | The file cannot be written | The program prints "Could not save the data file." and returns `False`. |
| Wrong login | Incorrect staff ID or password | `check_login()` returns `None`. The program shows "Wrong Staff ID or password. Please try again." and asks for the login again. |
| `KeyboardInterrupt` or `EOFError` | The user presses Ctrl+C or the input ends | The last lines of `Main.py` print "Program closed." and end the program normally. |
 
### Excerpt 1: handling invalid number input
 
```python
def ask_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("  Please type a number (digits only).")
            continue
        if number < minimum or number > maximum:
            print(f"  Please type a number from {minimum} to {maximum}.")
        else:
            return number
```
 
This function keeps asking until the user types a valid whole number inside the allowed range. If the user types letters, `int()` raises a `ValueError`, and the `except` block prints a message and returns to the start of the loop. If the number is outside the allowed range, a different message is shown. Only a valid number ends the loop.
 
### Excerpt 2: handling errors raised by the program's rules
 
```python
    try:
        record = borrow_item(data, student_id, staff["staff_id"], item_id, quantity, days)
    except ValueError as error:
        print(f"\033\n[91m{error}\033[0m")
        return
    save_data(data)
```
 
The `borrow_item()` function raises a `ValueError` when something is wrong, such as an unknown student ID or a quantity larger than the available stock. The screen catches the error, prints its message, and returns to the menu. Because the error is raised before the stock is changed, no data is modified. The data is saved only when no error occurs.
 
### Excerpt 3: closing the program safely
 
```python
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
```
 
This block lets the program end with a short message when the user presses Ctrl+C or when the input is closed, instead of showing a long error trace.
 
The errors handled by the program fall into two kinds. **Input-validation errors** are mistakes that users are expected to make, such as typing letters for a quantity, entering an unknown ID, or borrowing more than the available stock. The program raises these as a `ValueError` with a clear message, and the screen shows the message so the user can try again. **Unexpected programming errors** are problems the program does not plan for, such as a `KeyError` caused by a record with a missing field. These are not caught on purpose, because each `except` block names only the errors it expects, which keeps real bugs visible. One such case was found during testing and is described in Section J.
 
In summary, the program handles expected user and file errors with specific `try` and `except` blocks, so it responds with clear messages and keeps running instead of crashing.
 

## J. Testing, Debugging, and Results

The tests below were run on the program's functions and menu. The inputs and results are what the program actually displayed or stored.

| Test ID | Scenario | Input | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| T1 | Normal: add an item | `250mL Glass Beaker`, `Glassware`, `50`, `Pieces` | Item `I001` is created with 50 available | `I001` created; total 50, available 50 | Pass |
| T2 | Normal: add a student | `Keziah Cafe`, `k.cafe@gmail.com`, `BS Biology` | Student `S001` is created | `S001` created | Pass |
| T3 | Normal: borrow an item | `S001`, `I001`, quantity `5`, `3` days | Borrowing `B001` is created; available 50 → 45 | `B001` created with status Borrowed; available 45 | Pass |
| T4 | Normal: return with no damage | `B001`, `0` damaged | Status Returned; available back to 50 | Status Returned; available 50 | Pass |
| T5 | Boundary: borrow all remaining stock | quantity `50` (available is 50) | Accepted; available becomes 0 | Accepted; available 0 | Pass |
| T6 | Boundary/invalid: borrow when stock is 0 | quantity `1` (available is 0) | Rejected with a message | "Not enough stock. Only 0 available." | Pass |
| T7 | Invalid: non-numeric and out-of-range menu input | `abc`, empty Enter, `99`, then `5` (range 0–9) | Re-asks until a valid number is given | Showed "Please type a number (digits only)." twice, "Please type a number from 0 to 9." once, then accepted `5` | Pass |
| T8 | Invalid: bad email | `juan@@mail` | Student is rejected | "Email is not valid (example: juan@umindanao.edu.ph)." | Pass |
| T9 | Invalid: unknown student ID | `S999` | Borrowing is rejected | "Student ID not found." | Pass |
| T10 | Invalid: damaged units more than borrowed | borrowed 4, damaged `5` or `-1` | Return is rejected; borrowing stays Borrowed | "Damaged quantity must be from 0 to 4."; status still Borrowed | Pass |
| T11 | Normal: return with damage, then replace | return `B002` with 2 damaged of 50, then replace `D001` | Available 48 and damage Pending; after replace, available 50 and status Replaced | Available 48, `D001` Pending; after replace, available 50, status Replaced, resolution date saved | Pass |
| T12 | Invalid: duplicate email in different letter case | `K.CAFE@gmail.com` | Rejected | "A student with this email already exists." | Pass |
| T13 | Failure: data file missing | run with no `laboratory_asset_and_inventory.json` | Program starts and creates the file | File was created with four empty tables; program continued | Pass |
| T14 | Failure: unreadable data file | file contains `{ this is not json` | Message shown; program does not crash | "The saved file could not be read. Starting with empty records." | Pass |
| T15 | Invalid: wrong login | wrong ID/password twice, then `1001` with its correct password | Login is rejected each time and asked again; the correct login is accepted | Showed "Wrong Staff ID or password. Please try again." twice; then "Login successful. Welcome, Red Leigh Gonzales!" | Pass |
| T16 | Normal: data persists between runs | add an item, save, load again | Item is still there | The saved item was loaded again | Pass |

### Debugging observations

Below were the issues observed while testing the program. 

**Observation 1: Running the wrong file shows no output.**
 
- **Problem:** When `Laboratory_Asset_and_Inventory.py` was run in VS Code, nothing appeared in the terminal and the prompt returned immediately.
- **Cause:** This file contains only functions and no code that starts the program, so Python reads it and ends. The program starts from `Main.py`.
- **Correction:** Run `Main.py` instead, with both files kept in the same folder.
- **Verification:** After running `Main.py`, the login screen and the main menu appeared, and logging out showed "Logged out. Data saved. Thank you for using the system!"

**Observation 2: Invalid input is reported only after all prompts are answered.**

- **Problem:** When an invalid student ID was entered during a borrowing, the program did not report it right away. It still asked for the item ID, quantity, and number of days, and only then showed "Student ID not found."
- **Cause:** The IDs are checked only when `borrow_item()` is called, after every prompt has been answered.
- **Correction:** Not yet implemented. The planned fix is to check each input as soon as it is entered and ask again right away when it is invalid.
- **Verification:** The problem was confirmed by entering an unknown student ID on the borrow screen and noting that the remaining prompts were still shown before the error message appeared.

## K. Conclusion

Although it is still a prototype, the Laboratory Asset and Inventory System shows that the manual recording of laboratory borrowing and returning can be replaced by a simple and dependable program. Its main functions worked as intended during testing, and its input checks help keep the records accurate. The results suggest that a system of this kind can give laboratory staff a clearer and more organized view of their equipment and supplies.

As a prototype, however, the system is limited in scope and security. Its record structure is simplified, entries cannot be corrected or removed from the menu, and its handling of staff accounts and of unreadable data files is not yet suitable for real-world use. These limitations are described in Section D and affect how far the program can be relied on in its current form.

Several improvements are recommended for future versions. First, a single borrowing should be able to include several items, which reflects how laboratory borrowing is usually done. Second, the program should keep a backup copy of the data file before overwriting it, so that records are not lost. Third, users should be able to select categories, units, students, and items from a list instead of typing them, which would reduce errors. Finally, a graphical user interface would make recording transactions faster and easier for staff who are not familiar with a text-based menu. With these improvements, the system could develop from a prototype into a practical tool for daily laboratory operations.
