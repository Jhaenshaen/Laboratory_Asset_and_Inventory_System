# Import SQLite to manage the database.
import sqlite3

# Import contextmanager to handle database transactions.
from contextlib import contextmanager

# Set the default name of the database file.
DB_FILE = "laboratory_asset_and_inventory.db"


# Create a custom error for database problems.
class DatabaseError(Exception):
    pass


# Store the SQL commands used to create the database tables.
SCHEMA = """

-- Student Table: Store student information.
CREATE TABLE IF NOT EXISTS student (
    StudentID        INTEGER PRIMARY KEY,
    StudentFullName  TEXT    NOT NULL CHECK (length(trim(StudentFullName)) > 0),
    StudentEmail     TEXT    NOT NULL UNIQUE,
    Program          TEXT    NOT NULL CHECK (length(trim(Program)) > 0)
);

-- Laboratory Staff Table: Store laboratory staff information.
CREATE TABLE IF NOT EXISTS laboratory_staff (
    StaffID       INTEGER PRIMARY KEY,
    StaffName     TEXT NOT NULL CHECK (length(trim(StaffName)) > 0),
    StaffEmail    TEXT NOT NULL UNIQUE,
    PasswordHash  TEXT NOT NULL
);

-- Category Table: Store the categories of laboratory items.
CREATE TABLE IF NOT EXISTS category (
    CategoryID    TEXT PRIMARY KEY,
    CategoryName  TEXT NOT NULL UNIQUE CHECK (length(trim(CategoryName)) > 0)
);

-- Laboratory Items Table: Store the laboratory items and their quantities.
CREATE TABLE IF NOT EXISTS laboratory_items (
    ItemID             INTEGER PRIMARY KEY,
    CategoryID         TEXT    NOT NULL,
    ItemName           TEXT    NOT NULL CHECK (length(trim(ItemName)) > 0),
    TotalQuantity      INTEGER NOT NULL CHECK (TotalQuantity >= 0),
    QuantityAvailable  INTEGER NOT NULL DEFAULT 0
                       CHECK (QuantityAvailable >= 0 AND QuantityAvailable <= TotalQuantity),
    UnitType           TEXT    NOT NULL CHECK (length(trim(UnitType)) > 0),
    FOREIGN KEY (CategoryID) REFERENCES category (CategoryID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

-- Borrowing Table: Store each borrowing transaction.
CREATE TABLE IF NOT EXISTS borrowing (
    BorrowingID         INTEGER PRIMARY KEY AUTOINCREMENT,
    StudentID           INTEGER NOT NULL,
    StaffID             INTEGER NOT NULL,
    BorrowDate          TEXT    NOT NULL DEFAULT (date('now', 'localtime')),
    ExpectedReturnDate  TEXT    NOT NULL,
    CHECK (ExpectedReturnDate >= BorrowDate),
    FOREIGN KEY (StudentID) REFERENCES student (StudentID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (StaffID) REFERENCES laboratory_staff (StaffID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

-- Borrowing Detail Table: Store the items borrowed in each borrowing transaction.
CREATE TABLE IF NOT EXISTS borrowing_detail (
    BorrowingDetailID    INTEGER PRIMARY KEY AUTOINCREMENT,
    BorrowingID          INTEGER NOT NULL,
    ItemID               INTEGER NOT NULL,
    QuantityBorrowed     INTEGER NOT NULL DEFAULT 1 CHECK (QuantityBorrowed > 0),
    ItemConditionBefore  TEXT    NOT NULL DEFAULT 'good condition',
    UNIQUE (BorrowingID, ItemID),
    FOREIGN KEY (BorrowingID) REFERENCES borrowing (BorrowingID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (ItemID) REFERENCES laboratory_items (ItemID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

-- Return Record Table: Store the return records for borrowed items.
CREATE TABLE IF NOT EXISTS return_record (
    ReturnID           INTEGER PRIMARY KEY AUTOINCREMENT,
    BorrowingDetailID  INTEGER NOT NULL UNIQUE,
    StaffID            INTEGER NOT NULL,
    ReturnDate         TEXT    NOT NULL DEFAULT (date('now', 'localtime')),
    QuantityReturned   INTEGER NOT NULL CHECK (QuantityReturned >= 0),
    ReturnStatus       TEXT    NOT NULL DEFAULT 'Completed'
                       CHECK (length(trim(ReturnStatus)) > 0),
    Remarks            TEXT,
    FOREIGN KEY (BorrowingDetailID) REFERENCES borrowing_detail (BorrowingDetailID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (StaffID) REFERENCES laboratory_staff (StaffID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

-- Damage Item Table: Store information about damaged items.
CREATE TABLE IF NOT EXISTS damage_item (
    DamageRecordID     INTEGER PRIMARY KEY AUTOINCREMENT,
    BorrowingDetailID  INTEGER NOT NULL UNIQUE,
    QuantityDamaged    INTEGER NOT NULL DEFAULT 1 CHECK (QuantityDamaged > 0),
    DamageAssessment   TEXT    NOT NULL CHECK (length(trim(DamageAssessment)) > 0),
    ReplacementStatus  TEXT    NOT NULL DEFAULT 'Pending Replacement'
                       CHECK (ReplacementStatus IN ('Pending Replacement', 'Replaced')),
    ResolutionDate     TEXT,
    FOREIGN KEY (BorrowingDetailID) REFERENCES borrowing_detail (BorrowingDetailID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);
"""


# Handle database connection and database operations.
class Database:

    # Connect to the database and create its tables if they do not exist.
    def __init__(self, path=DB_FILE):
        self._path = path
        self._in_transaction = False
        try:
            self._conn = sqlite3.connect(path)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA foreign_keys = ON")
            self._conn.executescript(SCHEMA)
            self._conn.commit()
        except sqlite3.Error as error:
            raise DatabaseError(f"Could not open the database: {error}")

    # Return the location of the database file.
    @property
    def path(self):
        return self._path

    # Run an SQL command that adds, changes, or deletes data.
    def execute(self, sql, params=()):
        try:
            cursor = self._conn.execute(sql, params)
            if not self._in_transaction:
                self._conn.commit()
            return cursor
        except sqlite3.IntegrityError as error:
            if not self._in_transaction:
                self._conn.rollback()
            raise DatabaseError(self._friendly_message(str(error)))
        except sqlite3.Error as error:
            if not self._in_transaction:
                self._conn.rollback()
            raise DatabaseError(f"Database error: {error}")

    # Get all records that match the SQL query.
    def query_all(self, sql, params=()):
        try:
            return self._conn.execute(sql, params).fetchall()
        except sqlite3.Error as error:
            raise DatabaseError(f"Database error: {error}")

    # Get the first record that matches the SQL query.
    def query_one(self, sql, params=()):
        try:
            return self._conn.execute(sql, params).fetchone()
        except sqlite3.Error as error:
            raise DatabaseError(f"Database error: {error}")

    # Group database changes so they are saved together or cancelled if an error occurs.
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

    # Close the database connection.
    def close(self):
        self._conn.close()

    # Change database error messages into simpler messages.
    @staticmethod
    def _friendly_message(raw):
        if "UNIQUE constraint failed" in raw:
            return "That record already exists (a unique value is duplicated)."
        if "FOREIGN KEY constraint failed" in raw:
            return ("This action breaks a relationship: the record is still used by other "
                    "records, or it points to a record that does not exist.")
        if "CHECK constraint failed" in raw:
            return "A value is not allowed by the database rules."
        if "NOT NULL constraint failed" in raw:
            return "A required field is empty."
        return f"Database rule violated: {raw}"
