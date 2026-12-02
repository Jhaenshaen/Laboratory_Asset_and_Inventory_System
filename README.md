# Laboratory Asset and Inventory System

## Project Description

The Laboratory Asset and Inventory System is a desktop-based system designed to help laboratory staff manage and monitor laboratory equipment and supplies, as well as the daily borrowing and returning of items within a Biology Laboratory. It is intended for laboratory staff who use the system to replace manual paper records with a more organized and centralized record-keeping process.

To use the system, a staff member must first log in. The staff member can then register students and laboratory items, record borrowing transactions, and process returns, including damaged items. The system automatically updates the available quantity of each item whenever it is borrowed, returned, or replaced after being damaged. All records are stored in an SQLite database, allowing the information to remain available the next time the system is used.


## Features

- **Staff Login and Registration** – Allows staff members to log in using their credentials and register new staff accounts.
- **Student Search and Registration** – Allows staff to search for existing student records using their student ID or name and register new students when necessary.
- **Inventory Management** – Allows staff to add laboratory items, assign categories, and monitor available item quantities.
- **Item Borrowing** – Allows staff to select a student and laboratory item, specify the quantity and borrowing duration, and record the transaction.
- **Item Returning** – Allows staff to process returned items and update borrowing records and inventory quantities.
- **Damage Management** – Records damaged items reported during returns and allows staff to update their replacement status.
- **Record Monitoring** – Displays borrowing, inventory, and damaged item records through tables.
- **Input Validation and Notifications** – Checks user inputs and displays appropriate error, warning, and confirmation messages.

## Technologies Used

- Python 
- PyQt5 
- SQLite 
- JSON
- Visual Studio Code

## System Requirements

- Python 3.9 or newer
- Visual Studio Code
- PyQt5

## Installation and Setup

### 1. Download or Clone the Project

Download the project files and extract them into your preferred folder.

### 2. Open the Project

Open the project folder in Visual Studio Code.

### 3. Install the Required Library

Open the VS Code terminal and execute:

```bash
pip install PyQt5
```

### 4. Run the Application

Execute the following command in the terminal:

```bash
python main.py
```

*Note: Make sure you are in the main project directory before running the command.*

## Default Login Credentials

| Staff ID | Password |
|---|---|
| 1001 | gonzales1001 |
| 2002 | apurada2002 |
| 3003 | francisco3003 |

## Database Information

The system uses SQLite as its database to store and manage laboratory records.

The database includes the following records:

- Students
- Laboratory Staff
- Item Categories
- Laboratory Inventory
- Borrowing Transactions
- Borrowing Details
- Return Records
- Damaged Items

Initial records can also be loaded from JSON files.

## Project Structure

```
Laboratory_Asset_and_Inventory_System/
├── main.py                      # Start the program here
├── check_setup                  # Checks that the setup is ready before running
├── README.md                    # Project description and instructions
├── data/                        # SQLite database is created here automatically
├── src/
│   ├── models/
│   │   └── models.py            # OOP classes (Person, Student, LabStaff, LabItem, ...)
│   ├── database/
│   │   ├── database.py          # SQLite connection and table schema
│   │   └── seed_data.py         # Starting data (staff and categories)
│   ├── services/
│   │   └── lab_service.py       # Business logic (borrow, return, replace, ...)
│   └── gui/
│       └── main_window.py       # PyQt5 windows (login, tabs, dialogs)
├── tests/
│   └── test_backend.py           # Automated tests (44 checks)
└── prototype/                   # Earlier console and JSON-based prototype
```

**How the layers connect:**
`GUI (main_window.py) → Service (lab_service.py) → OOP models (models.py) + SQLite (database.py)`

## Developers

**Project Title:** Laboratory Asset and Inventory System

**Course/Program:** Bachelor of Science in Computer Science

**Institution:** University of Mindanao

**Authors**
- Quiñones, Jhaenshaen
- Romano, Patricia Blanch

**Academic Year:** 2026 - 2027

## Project Purpose

This project was developed as part of the Undergraduate Final Project for CS26 to apply Python programming, Object-Oriented Programming (OOP)database management, and graphical user interface development concepts in developing a Laboratory Asset and Inventory System.

