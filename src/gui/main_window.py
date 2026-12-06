# PyQt tools used to create the application window and its controls.
from PyQt5.QtCore import Qt # For alignment, display, and other interface settings.
from PyQt5.QtGui import QColor # To set the colors used in the system.
from PyQt5.QtWidgets import (
    QComboBox, QDialog, QFormLayout, QGroupBox, QHBoxLayout,
    QCompleter, QInputDialog, QLabel, QLineEdit, QMainWindow, QMessageBox, QPushButton,
    QSpinBox, QTableWidget, QTableWidgetItem, QTabWidget, QVBoxLayout, QWidget 
) # Used to create the application's interface.

from src.database.database import DatabaseError
from src.models.models import DamageRecord

ERRORS = (ValueError, DatabaseError)

# Set the colors, fonts, and the overall appearance of the system.
STYLE = """
QWidget { font-family: Arial; font-size: 10pt; }
QMainWindow { background: #f4f6f9; }
QTabWidget::pane {
    border: 1px solid #B0BEC5;
    background-color: white;
}

QTabBar::tab {
    background-color: #D1D5DB;
    color: #1F2937;
    padding: 10px 20px;
    border: 1px solid #9CA3AF;
}

QTabBar::tab:hover {
    background-color: #E5E7EB;
    color: #111827;
}

QTabBar::tab:selected {
    background-color: #1E293B;
    color: white;
    border: 1px solid #1E293B;
}
QPushButton {
    background-color: #1E3A8A;
    color: white;
    padding: 8px 16px;
    border: none;
    border-radius: 6px;
}

QPushButton:hover {
    background-color: #475569;
}

QPushButton:pressed {
    background-color: #1E293B;
}
QGroupBox { font-weight: bold; margin-top: 10px; padding: 10px; }
QLineEdit, QComboBox, QSpinBox { padding: 6px; }
QTableWidget { background: white; alternate-background-color: #f3f6fa; }
"""

# Create a table that users can select from but cannot edit directly.
def make_table():
    table = QTableWidget()
    table.setEditTriggers(QTableWidget.NoEditTriggers)
    table.setSelectionBehavior(QTableWidget.SelectRows)
    table.setSelectionMode(QTableWidget.SingleSelection)
    table.setAlternatingRowColors(True)
    table.horizontalHeader().setStretchLastSection(True)
    return table

# Display the given records in a table. Selected rows can be highlighted in red.
def fill_table(table, headers, rows, highlight_rows=()):
    table.setColumnCount(len(headers))
    table.setHorizontalHeaderLabels(headers)
    table.setRowCount(len(rows))
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            cell = QTableWidgetItem(str(value))
            if r in highlight_rows:
                cell.setForeground(QColor("#c0392b"))
            table.setItem(r, c, cell)
    table.resizeColumnsToContents()

# Get the ID from the selected table row.
def selected_id(table):
    row = table.currentRow()
    return table.item(row, 0).text() if row >= 0 else None

# Window for creating a new staff account.
class StaffSignupDialog(QDialog):
    def __init__(self, service, parent=None):
        super().__init__(parent)
        self.service = service
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.setWindowTitle("Register New Staff")
        self.setMinimumWidth(360)
        self.staff_id = QLineEdit()
        self.name = QLineEdit()
        self.email = QLineEdit()
        self.password = QLineEdit()
         # Hide the password while it is being typed.
        self.password.setEchoMode(QLineEdit.Password)
        self.confirm = QLineEdit()
        self.confirm.setEchoMode(QLineEdit.Password)
        form = QFormLayout()
        form.addRow("Staff ID:", self.staff_id)
        form.addRow("Full name:", self.name)
        form.addRow("Email:", self.email)
        form.addRow("Password:", self.password)
        form.addRow("Confirm password:", self.confirm)
        create = QPushButton("Create Staff Account")
        # Run create_account when the button is clicked.
        create.clicked.connect(self.create_account)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h3>New Staff Registration</h3>"))
        layout.addLayout(form)
        layout.addWidget(create)

    # Check the password and save the new staff account.
    def create_account(self):
        if self.password.text() != self.confirm.text():
            QMessageBox.warning(self, "Password mismatch", "The passwords do not match.")
            return
        try:
            self.service.add_staff(self.staff_id.text(), self.name.text(),
                                   self.email.text(), self.password.text())
        except ERRORS as error:
            QMessageBox.warning(self, "Cannot register", str(error))
            return
        QMessageBox.information(self, "Success", "Staff account created. You can now log in.")
        self.accept()

# Login window for laboratory staff.
class LoginDialog(QDialog):
    def __init__(self, service):
        super().__init__()
        self.service = service
        self.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        self.staff = None
        self.setWindowTitle("Laboratory Asset and Inventory System")
        self.setMinimumWidth(380)
        self.staff_id = QLineEdit()
        self.staff_id.setPlaceholderText("Enter your staff ID")
        self.password = QLineEdit()
        self.password.setPlaceholderText("Enter your password")
        self.password.setEchoMode(QLineEdit.Password)
        login = QPushButton("Login")
        signup = QPushButton("Register New Staff")
        login.clicked.connect(self.try_login)
        self.password.returnPressed.connect(self.try_login)
        signup.clicked.connect(self.open_signup)
        form = QFormLayout()
        form.addRow("Staff ID:", self.staff_id)
        form.addRow("Password:", self.password)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h2>Laboratory Asset and Inventory System</h2>"))
        layout.addWidget(QLabel("Staff access"))
        layout.addLayout(form)
        layout.addWidget(login)
        layout.addWidget(signup)

    # Open the staff registration window. 
    def open_signup(self):
        StaffSignupDialog(self.service, self).exec_()
    # Check the entered staff ID and password.
    def try_login(self):
        staff = self.service.login(self.staff_id.text().strip(), self.password.text())
        if staff is None:
            QMessageBox.warning(self, "Login failed", "Incorrect staff ID or password.")
            self.password.clear()
            return
        self.staff = staff
        self.accept()

# Window for searching, selecting, or registering a student.
class StudentPickerDialog(QDialog):
    """Search school ID; choose a saved student or register a new one."""
    def __init__(self, service, parent=None):
        super().__init__(parent)
        self.service = service
        self.student = None
        self.setWindowTitle("Find Student")
        self.setMinimumSize(650, 430)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search by school-issued Student ID...")
        self.search.textChanged.connect(self.refresh)
        self.table = make_table()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Student ID", "Full name", "Email", "Program"])
        choose = QPushButton("Use Selected Student")
        new_student = QPushButton("Register New Student")
        update_student = QPushButton("Update")
        delete_student = QPushButton("Delete")
        choose.clicked.connect(self.choose_student)
        new_student.clicked.connect(self.register_student)
        update_student.clicked.connect(self.update_selected_student)
        delete_student.clicked.connect(self.delete_selected_student)
        buttons = QHBoxLayout()
        buttons.addWidget(choose)
        buttons.addWidget(new_student)
        buttons.addStretch()
        buttons.addWidget(update_student)
        buttons.addWidget(delete_student)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("<h3>Student ID Search</h3>"))
        layout.addWidget(self.search)
        layout.addWidget(self.table)
        layout.addLayout(buttons)
        self.refresh()

    # Update the student table based on the search text.
    def refresh(self):
        term = self.search.text().strip().lower()
        students = [s for s in self.service.list_students()
                    if term in str(s.id).lower() or term in s.full_name.lower()]
        fill_table(self.table, ["Student ID", "Full name", "Email", "Program"],
                   [(s.id, s.full_name, s.email, s.program) for s in students])
        
    # Use the student selected from the table.
    def choose_student(self):
        sid = selected_id(self.table)
        if sid is None:
            QMessageBox.information(self, "Select student", "Select a student record first.")
            return
        self.student = self.service.get_student(int(sid))
        self.accept()

    # Edit the selected student's information.
    def update_selected_student(self):
        sid = selected_id(self.table)
        if sid is None:
            QMessageBox.information(self, "Select student", "Select a student record first.")
            return
        student = self.service.get_student(int(sid))
        if student is None:
            self.refresh()
            QMessageBox.warning(self, "Record not found", "The selected student no longer exists.")
            return

        dialog = QDialog(self)
        dialog.setWindowTitle("Update Student")
        name, email, program = QLineEdit(student.full_name), QLineEdit(student.email), QLineEdit(student.program)
        form = QFormLayout(dialog)
        form.addRow("Student ID:", QLabel(str(student.id)))
        form.addRow("Full name:", name)
        form.addRow("Email:", email)
        form.addRow("Program:", program)
        save = QPushButton("Save Changes")
        form.addRow(save)

        def save_changes():
            try:
                self.service.update_student(student.id, name.text(), email.text(), program.text())
            except ERRORS as error:
                QMessageBox.warning(dialog, "Cannot update", str(error))
                return
            self.refresh()
            QMessageBox.information(dialog, "Update Successful", "Student record successfully updated.")
            dialog.accept()

        save.clicked.connect(save_changes)
        dialog.exec_()

    # Delete the selected student after confirmation.
    def delete_selected_student(self):
        sid = selected_id(self.table)
        if sid is None:
            QMessageBox.information(self, "Select student", "Select a student record first.")
            return
        reply = QMessageBox.question(
            self, "Delete Student",
            f"Are you sure you want to delete student ID {sid}?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply != QMessageBox.Yes:
            return
        try:
            self.service.delete_student(int(sid))
        except ERRORS as error:
            QMessageBox.warning(self, "Cannot delete", str(error))
            return
        self.refresh()
        QMessageBox.information(self, "Delete Successful", "Student record successfully deleted.")

    # Open a form for adding a new student.
    def register_student(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Register Student")
        sid, name, email, program = QLineEdit(), QLineEdit(), QLineEdit(), QLineEdit()
        sid.setPlaceholderText("Enter the ID printed on the school ID")
        form = QFormLayout()
        form.addRow("School-issued Student ID:", sid)
        form.addRow("Full name:", name)
        form.addRow("Email:", email)
        form.addRow("Program:", program)
        save = QPushButton("Save Student")
        form.addRow(save)
        dialog.setLayout(form)

        # Check if the student already exists, then save the new record.
        def save_record():
            typed_id = sid.text().strip()
            existing = self.service.get_student(int(typed_id)) if typed_id.isdigit() else None
            if existing:
                QMessageBox.information(dialog, "Student already exists",
                    f"{existing.full_name} ({existing.id}) is already recorded. Select that record.")
                self.search.setText(str(existing.id))
                dialog.reject()
                return
            try:
                self.student = self.service.add_student(sid.text(), name.text(),
                                                        email.text(), program.text())
            except ERRORS as error:
                QMessageBox.warning(dialog, "Cannot register", str(error))
                return
            QMessageBox.information(
                dialog, "Registration Successful",
                "Student successfully registered!"
            )
            dialog.accept()
            self.accept()

        save.clicked.connect(save_record)
        dialog.exec_()

# Main window of the system with the Borrow / Return, Damage, and Inventory tabs.
class MainWindow(QMainWindow):
    def __init__(self, service, staff):
        super().__init__()
        self.service = service
        self.staff = staff
        self.selected_student = None
        self.logged_out = False          
        self.setWindowTitle("Laboratory Asset and Inventory System")
        self.resize(1050, 680)

        header = QHBoxLayout()
        header.addWidget(QLabel("<h2>Laboratory Asset and Inventory System</h2>"))
        header.addStretch()
        header.addWidget(QLabel(f"Signed in: {staff.full_name}"))
        logout = QPushButton("Logout")
        logout.clicked.connect(self.logout)
        header.addWidget(logout)

        # Add the three main sections of the system.
        self.tabs = QTabWidget()
        self.tabs.addTab(self.build_transactions_tab(), "Borrow / Return")
        self.tabs.addTab(self.build_damages_tab(), "Damage")
        self.tabs.addTab(self.build_inventory_tab(), "Inventory")

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addLayout(header)
        layout.addWidget(self.tabs)
        self.setCentralWidget(central)
        self.refresh_all() # Add the three main sections of the system.
        self.statusBar().showMessage("Ready")

    def error(self, message):
        QMessageBox.warning(self, "Cannot continue", message)

    # Create the tab used for borrowing and returning items.
    def build_transactions_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        student_box = QGroupBox("Student")
        student_layout = QHBoxLayout(student_box)
        self.student_label = QLabel("No student selected")
        search_student = QPushButton("Search Student ID")
        search_student.clicked.connect(self.pick_student)
        student_layout.addWidget(self.student_label, 1)
        student_layout.addWidget(search_student)
        layout.addWidget(student_box)

        borrow_box = QGroupBox("Borrow an Item")
        self.borrow_item = QComboBox()
        # Allow staff to type an item name or choose from the list.
        self.borrow_item.setEditable(True)
        self.borrow_item.setInsertPolicy(QComboBox.NoInsert)
        self.borrow_item.setPlaceholderText("Type an item name or ID to search...")
        self.borrow_item.setCompleter(QCompleter(self.borrow_item.model(), self.borrow_item))
        self.borrow_item.completer().setCaseSensitivity(Qt.CaseInsensitive)
        self.borrow_item.completer().setFilterMode(Qt.MatchContains)
        self.borrow_qty = QSpinBox()
        self.borrow_qty.setRange(1, 100000)
        self.borrow_days = QSpinBox()
        self.borrow_days.setRange(1, 30)
        borrow = QPushButton("Confirm Borrow")
        borrow.clicked.connect(self.on_borrow)
        form = QFormLayout(borrow_box)
        form.addRow("Item:", self.borrow_item)
        form.addRow("Quantity:", self.borrow_qty)
        form.addRow("Borrow duration (days):", self.borrow_days)
        form.addRow("", borrow)
        layout.addWidget(borrow_box)

        layout.addWidget(QLabel("<b>Borrowing Records</b>"))
        self.borrowings_table = make_table()
        layout.addWidget(self.borrowings_table, 1)
        return_button = QPushButton("Return Selected Borrowing")
        update_button = QPushButton("Update")
        delete_button = QPushButton("Delete")
        return_button.clicked.connect(self.on_return)
        update_button.clicked.connect(self.on_update_borrowing)
        delete_button.clicked.connect(self.on_delete_borrowing)
        action_row = QHBoxLayout()
        action_row.addWidget(return_button)
        action_row.addStretch()
        action_row.addWidget(update_button)
        action_row.addWidget(delete_button)
        layout.addLayout(action_row)
        return tab
    
    # Create the tab that displays damaged items.
    def build_damages_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(QLabel("<h3>Damaged Items</h3>"))
        self.damages_table = make_table()
        layout.addWidget(self.damages_table)
        replace = QPushButton("Mark Selected as Replaced")
        update_button = QPushButton("Update")
        delete_button = QPushButton("Delete")
        replace.clicked.connect(self.on_replace)
        update_button.clicked.connect(self.on_update_damage)
        delete_button.clicked.connect(self.on_delete_damage)
        action_row = QHBoxLayout()
        action_row.addWidget(replace)
        action_row.addStretch()
        action_row.addWidget(update_button)
        action_row.addWidget(delete_button)
        layout.addLayout(action_row)
        return tab

    # Create the tab for adding and viewing laboratory items.
    def build_inventory_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        group = QGroupBox("Add Laboratory Item")
        self.item_name = QLineEdit()
        self.item_category = QComboBox()
        self.item_category.setEditable(True)
        self.item_qty = QSpinBox()
        self.item_qty.setRange(1, 10000)
        self.item_unit = QLineEdit()
        add = QPushButton("Add Item")
        add.clicked.connect(self.on_add_item)
        form = QFormLayout(group)
        form.addRow("Item name:", self.item_name)
        form.addRow("Category:", self.item_category)
        form.addRow("Total quantity:", self.item_qty)
        form.addRow("Unit:", self.item_unit)
        form.addRow("", add)
        layout.addWidget(group)
        layout.addWidget(QLabel("<b>Current Inventory</b>"))
        self.inventory_table = make_table()
        layout.addWidget(self.inventory_table, 1)
        update_button = QPushButton("Update")
        delete_button = QPushButton("Delete")
        update_button.clicked.connect(self.on_update_item)
        delete_button.clicked.connect(self.on_delete_item)
        action_row = QHBoxLayout()
        action_row.addStretch()
        action_row.addWidget(update_button)
        action_row.addWidget(delete_button)
        layout.addLayout(action_row)
        return tab

    # Open the student search window and save the selected student.
    def pick_student(self):
        dialog = StudentPickerDialog(self.service, self)
        if dialog.exec_() == QDialog.Accepted and dialog.student:
            self.selected_student = dialog.student
            self.student_label.setText(
                f"{dialog.student.id} — {dialog.student.full_name} "
                f"({dialog.student.program})")
            self.show_message("Student selected.")

    # Refresh all tables so they show the latest database records.
    def refresh_all(self):
        try:
            self.refresh_inventory()
            self.refresh_borrowings()
            self.refresh_damages()
        except DatabaseError as error:
            self.error(str(error))

    # Create a dictionary that connects category IDs to category names.
    def category_names(self):
        return {c.category_id: c.name for c in self.service.list_categories()}

     # Create a dictionary that connects item IDs to item names.
    def item_names(self):
        return {i.item_id: i.name for i in self.service.list_items()}

    # Update the inventory table and the item/category drop-down lists.
    def refresh_inventory(self):
        items = self.service.list_items()
        category_names = self.category_names()
        rows = [(i.item_id, i.name, category_names.get(i.category_id, i.category_id),
                 i.quantity_available, i.total_quantity, i.unit) for i in items]
        fill_table(self.inventory_table,
                   ("Item ID", "Item", "Category", "Available", "Total", "Unit"), rows)
        previous = self.borrow_item.currentData()
        self.borrow_item.clear()
        for item in items:
            self.borrow_item.addItem(
                f"{item.item_id} — {item.name} ({item.quantity_available} available)",
                item.item_id)
        idx = self.borrow_item.findData(previous)
        if idx >= 0:
            self.borrow_item.setCurrentIndex(idx)
        current = self.item_category.currentText()
        categories = sorted({"Equipment", "Glassware", "Consumables"} |
                            set(category_names.values()))
        self.item_category.clear()
        self.item_category.addItems(categories)
        if current:
            self.item_category.setCurrentText(current)

    # Update borrowing records and mark overdue records in red.
    def refresh_borrowings(self):
        students = {s.id: s.full_name for s in self.service.list_students()}
        item_names = self.item_names()
        rows, overdue = [], set()
        for index, b in enumerate(self.service.list_borrowings()):
            returned = self.service.is_fully_returned(b)
            if b.is_overdue(returned):
                overdue.add(index)
            item_text = ", ".join(str(item_names.get(d.item_id, d.item_id)) for d in b.details)
            quantity = sum(d.quantity_borrowed for d in b.details)
            status = "Returned" if returned else "Borrowed"
            rows.append((b.borrowing_id, students.get(b.student_id, b.student_id),
                         item_text, quantity,
                         b.borrow_date, b.expected_return_date,
                         "OVERDUE" if b.is_overdue(returned) else status))
        fill_table(self.borrowings_table,
                   ("Borrowing ID", "Student", "Item", "Qty", "Borrowed", "Due", "Status"),
                   rows, overdue)

    # Update the table showing damaged items and their replacement status.
    def refresh_damages(self):
        item_names = self.item_names()
        rows = []
        for d in self.service.list_damages():
            detail = self.service.get_detail(d.detail_id)
            item_id = detail.item_id if detail else "-"
            # the prototype showed "Pending"; the database stores "Pending Replacement"
            status = "Pending" if d.replacement_status == DamageRecord.PENDING else d.replacement_status
            rows.append((d.damage_id, item_names.get(item_id, item_id),
                         d.quantity_damaged, d.assessment, status,
                         d.resolution_date or "-"))
        fill_table(self.damages_table,
                   ("Damage ID", "Item", "Qty", "Assessment", "Status", "Resolved on"), rows)

    # Check the borrowing details and save the transaction.
    def on_borrow(self):
        if not self.selected_student:
            self.error("Search for and select a student before borrowing.")
            return
        typed_item = self.borrow_item.currentText().strip()
        item_id = self.borrow_item.currentData()
        if item_id is None and typed_item:
            # Allow an exact item name or item ID to be typed manually.
            match = next((item for item in self.service.list_items()
                          if typed_item.casefold() in
                          (item.name.casefold(), str(item.item_id).casefold())), None)
            if match:
                item_id = match.item_id
        if item_id is None:
            self.error("Type an exact item name or item ID, or choose an item from the suggestions.")
            return
        try:
            record = self.service.borrow_item(self.selected_student.id, self.staff.id, item_id,
                                              self.borrow_qty.value(), self.borrow_days.value())
        except ERRORS as error:
            self.error(str(error))
            return
       # Refresh the tables after saving the borrowing transaction.
        self.refresh_all()
        self.show_message(f"Borrowing {record.borrowing_id} saved. Due: {record.expected_return_date}.")
        QMessageBox.information(
            self, "Borrowing Successful",
            f"Borrowing transaction successfully recorded!\n\n"
            f"Borrowing ID: {record.borrowing_id}\n"
            f"Due date: {record.expected_return_date}"
        )

    # Process the return and record any damaged items.
    def on_return(self):
        borrowing_id = selected_id(self.borrowings_table)
        if not borrowing_id:
            self.error("Select a borrowing record first.")
            return
        borrowing = self.service.get_borrowing(int(borrowing_id))
        if self.service.is_fully_returned(borrowing):
            self.error("This borrowing was already returned.")
            return
        quantity = sum(d.quantity_borrowed for d in borrowing.details)
        damaged, ok = QInputDialog.getInt(
            self, "Return Item", f"How many are damaged (0–{quantity})?",
            0, 0, quantity)
        if not ok:
            return
        remarks = ""
        if damaged:
            remarks, ok = QInputDialog.getText(self, "Damage Details", "Describe the damage:")
            if not ok:
                return
        try:
            _, damage = self.service.return_borrowing(int(borrowing_id), self.staff.id,
                                                      damaged, remarks)
        except ERRORS as error:
            self.error(str(error))
            return
        self.refresh_all()
        self.show_message("Item returned." + (f" Damage record {damage.damage_id} created." if damage else ""))
        damage_count = 1 if damage else 0
        if damage_count > 0:
            message = (
                "Item successfully returned!\n\n"
                f"{damage_count} damage record(s) created and listed "
                "in the Damage tab."
            )
        else:
            message = "Item successfully returned!"
        QMessageBox.information(self, "Return Successful", message)

    # Mark a damage record as replaced and update the inventory.
    def on_replace(self):
        damage_id = selected_id(self.damages_table)
        if not damage_id:
            self.error("Select a damage record first.")
            return
        try:
            self.service.replace_damaged(int(damage_id))
        except ERRORS as error:
            self.error(str(error))
            return
        self.refresh_all()
        self.show_message("Damage record marked as replaced.")
        QMessageBox.information(
            self, "Replacement Successful",
            "Damaged item successfully replaced and returned to inventory!"
        )

    # Change the expected return date of the selected borrowing.
    def on_update_borrowing(self):
        borrowing_id = selected_id(self.borrowings_table)
        if not borrowing_id:
            self.error("Select a borrowing record first.")
            return
        borrowing = self.service.get_borrowing(int(borrowing_id))
        if borrowing is None:
            self.refresh_borrowings()
            self.error("Borrowing record not found.")
            return
        current = borrowing.expected_return_date.isoformat()
        new_date, ok = QInputDialog.getText(
            self, "Update Borrowing", "New expected return date (YYYY-MM-DD):",
            QLineEdit.Normal, current)
        if not ok:
            return
        try:
            self.service.update_due_date(int(borrowing_id), new_date.strip())
        except ERRORS as error:
            self.error(str(error))
            return
        self.refresh_borrowings()
        QMessageBox.information(self, "Update Successful", "Borrowing record successfully updated.")

    # Delete a borrowing that has not had any items returned.
    def on_delete_borrowing(self):
        borrowing_id = selected_id(self.borrowings_table)
        if not borrowing_id:
            self.error("Select a borrowing record first.")
            return
        reply = QMessageBox.question(
            self, "Delete Borrowing",
            f"Are you sure you want to delete borrowing ID {borrowing_id}? "
            "Its borrowed stock will be restored.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply != QMessageBox.Yes:
            return
        try:
            self.service.delete_borrowing(int(borrowing_id))
        except ERRORS as error:
            self.error(str(error))
            return
        self.refresh_all()
        QMessageBox.information(self, "Delete Successful", "Borrowing record successfully deleted.")

    # Edit the selected pending damage record.
    def on_update_damage(self):
        damage_id = selected_id(self.damages_table)
        if not damage_id:
            self.error("Select a damage record first.")
            return
        damage = self.service.get_damage(int(damage_id))
        if damage is None:
            self.refresh_damages()
            self.error("Damage record not found.")
            return
        if damage.replacement_status != DamageRecord.PENDING:
            self.error("A replaced damage record cannot be edited.")
            return

        dialog = QDialog(self)
        dialog.setWindowTitle("Update Damage Record")
        quantity = QSpinBox()
        quantity.setRange(1, 100000)
        quantity.setValue(damage.quantity_damaged)
        assessment = QLineEdit(damage.assessment)
        form = QFormLayout(dialog)
        form.addRow("Quantity damaged:", quantity)
        form.addRow("Damage assessment:", assessment)
        save = QPushButton("Save Changes")
        form.addRow(save)

        def save_changes():
            try:
                self.service.update_damage(int(damage_id), quantity.value(), assessment.text())
            except ERRORS as error:
                QMessageBox.warning(dialog, "Cannot update", str(error))
                return
            self.refresh_damages()
            QMessageBox.information(dialog, "Update Successful", "Damage record successfully updated.")
            dialog.accept()

        save.clicked.connect(save_changes)
        dialog.exec_()

    # Delete a selected pending damage record after confirmation.
    def on_delete_damage(self):
        damage_id = selected_id(self.damages_table)
        if not damage_id:
            self.error("Select a damage record first.")
            return
        reply = QMessageBox.question(
            self, "Delete Damage Record",
            f"Are you sure you want to delete damage record {damage_id}?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply != QMessageBox.Yes:
            return
        try:
            self.service.delete_damage(int(damage_id))
        except ERRORS as error:
            self.error(str(error))
            return
        self.refresh_all()
        QMessageBox.information(self, "Delete Successful", "Damage record successfully deleted.")

    # Edit the selected inventory item's descriptive information.
    def on_update_item(self):
        item_id = selected_id(self.inventory_table)
        if not item_id:
            self.error("Select an inventory item first.")
            return
        item = self.service.get_item(int(item_id))
        if item is None:
            self.refresh_inventory()
            self.error("Inventory item not found.")
            return
        category_names = self.category_names()

        dialog = QDialog(self)
        dialog.setWindowTitle("Update Inventory Item")
        name = QLineEdit(item.name)
        category = QComboBox()
        category.setEditable(True)
        category.addItems(sorted(set(category_names.values())))
        category.setCurrentText(category_names.get(item.category_id, item.category_id))
        unit = QLineEdit(item.unit)
        form = QFormLayout(dialog)
        form.addRow("Item ID:", QLabel(str(item.item_id)))
        form.addRow("Item name:", name)
        form.addRow("Category:", category)
        form.addRow("Unit:", unit)
        form.addRow("Available quantity:", QLabel(str(item.quantity_available)))
        form.addRow("Total quantity:", QLabel(str(item.total_quantity)))
        save = QPushButton("Save Changes")
        form.addRow(save)

        def save_changes():
            category_name = category.currentText().strip()
            try:
                category_record = self.service.get_or_create_category(category_name)
                self.service.update_item(item.item_id, category_record.category_id,
                                         name.text().strip(), unit.text().strip())
            except ERRORS as error:
                QMessageBox.warning(dialog, "Cannot update", str(error))
                return
            self.refresh_all()
            QMessageBox.information(dialog, "Update Successful", "Inventory item successfully updated.")
            dialog.accept()

        save.clicked.connect(save_changes)
        dialog.exec_()

    # Delete a selected inventory item after confirmation.
    def on_delete_item(self):
        item_id = selected_id(self.inventory_table)
        if not item_id:
            self.error("Select an inventory item first.")
            return
        reply = QMessageBox.question(
            self, "Delete Inventory Item",
            f"Are you sure you want to delete item ID {item_id}?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply != QMessageBox.Yes:
            return
        try:
            self.service.delete_item(int(item_id))
        except ERRORS as error:
            self.error(str(error))
            return
        self.refresh_all()
        QMessageBox.information(self, "Delete Successful", "Inventory item successfully deleted.")

    # Add a new item to the laboratory inventory.
    def on_add_item(self):
        try:
            item = self.service.add_inventory_item(self.item_name.text(),
                                                   self.item_category.currentText(),
                                                   self.item_qty.value(),
                                                   self.item_unit.text())
        except ERRORS as error:
            self.error(str(error))
            return
        self.item_name.clear()
        self.item_unit.clear()
        self.item_qty.setValue(1)
        self.refresh_inventory()
        self.show_message(f"Item {item.item_id} added.")

    # Show a short message in the status bar at the bottom of the window.
    def show_message(self, message):
        self.statusBar().showMessage(message, 6000)

    # Ask for confirmation before logging out.
    def logout(self):
        reply = QMessageBox.question(
            self,
            "Logout",
            "Are you sure you want to log out?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            # main.py sees logged_out = True and opens the login window again
            self.logged_out = True
            self.close()

    # Allow the window to close. Database changes are already saved by the service.
    def closeEvent(self, event):
        # The prototype called save_data(). Every action is already saved to SQLite.
        event.accept()
   