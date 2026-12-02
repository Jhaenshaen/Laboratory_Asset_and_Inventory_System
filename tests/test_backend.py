import os
import tempfile
from datetime import date, timedelta

from src.database.database import Database, DatabaseError
from src.models.models import Person, Student, LabStaff
from src.database.seed_data import seed
from src.services.lab_service import LabService

results = []


def check(test_id, description, condition):
    results.append((test_id, description, bool(condition)))
    print(f"{test_id}  {'PASS' if condition else 'FAIL'}  {description}")


def raises(exception_type, function, *args, **kwargs):
    try:
        function(*args, **kwargs)
    except exception_type as error:
        return str(error)
    return None


folder = tempfile.mkdtemp()
db = Database(os.path.join(folder, "test.db"))
service = LabService(db)
seed(service)

check("C1", "Create: student added and can be read back",
      service.add_student(555001, "Juan Dela Cruz", "juan@umindanao.edu.ph", "BS Biology")
      and service.get_student(555001).program == "BS Biology")
check("C2", "Read: seeded items are listed", len(service.list_items()) == 6)
service.update_student(555001, "Juan D. Cruz", "juan@umindanao.edu.ph", "BS Chemistry")
check("C3", "Update: student program changed", service.get_student(555001).program == "BS Chemistry")
service.delete_student(555001)
check("C4", "Delete: student removed", service.get_student(555001) is None)
check("C5", "Duplicate email is rejected",
      raises(DatabaseError, service.add_student, 555002, "Someone", "k.cafe@gmail.com", "BS Biology"))
check("C6", "Invalid email is rejected",
      raises(ValueError, service.add_student, 555003, "Someone", "juan@@mail", "BS Biology"))

# ---- encapsulation / inheritance / polymorphism ----
item = service.get_item(4002)
check("O1", "Encapsulation: stock has no setter",
      raises(AttributeError, setattr, item, "quantity_available", 999) is not None)
check("O2", "Encapsulation: reduce_stock rejects more than available",
      raises(ValueError, item.reduce_stock, 51))
people = [service.get_student(345698), service.get_staff(1001)]
check("O3", "Inheritance: Student and LabStaff are Person objects",
      all(isinstance(p, Person) for p in people))
check("O4", "Polymorphism: same call, different output",
      [p.get_role() for p in people] == ["Student", "Laboratory Staff"]
      and "BS Biology" in people[0].display_info() and "BS Biology" not in people[1].display_info())

# ---- login ----
check("L1", "Login: correct ID and password", service.login("1001", "staff1001") is not None)
check("L2", "Login: wrong password rejected", service.login("1001", "wrongpass") is None)
check("L3", "Login: unknown / non-numeric ID rejected",
      service.login("9999", "staff1001") is None and service.login("abc", "x") is None)
check("L4", "Password is stored hashed, not plain",
      "staff1001" not in service.get_staff(1001).password_hash)

# ---- borrow transaction ----
borrowing = service.borrow(345698, 1001, [(4002, 5, "good condition"), (4003, 10, "")], days=3)
check("B1", "Borrow with 2 item lines: both lines saved", len(service.get_borrowing(borrowing.borrowing_id).details) == 2)
check("B2", "Borrow reduces stock (beaker 50 -> 45, test tube 100 -> 90)",
      service.get_item(4002).quantity_available == 45 and service.get_item(4003).quantity_available == 90)
check("B3", "Due date = today + 3 days",
      borrowing.expected_return_date == date.today() + timedelta(days=3))

before = len(service.list_borrowings())
message = raises(ValueError, service.borrow, 345698, 1001, [(4001, 2, ""), (4002, 999, "")], 2)
check("B4", "Rollback: second line fails, whole borrowing is cancelled",
      message and len(service.list_borrowings()) == before and service.get_item(4001).quantity_available == 15)
check("B5", "Unknown student rejected", raises(ValueError, service.borrow, 111, 1001, [(4001, 1, "")], 1))
check("B6", "Days above 30 rejected", raises(ValueError, service.borrow, 345698, 1001, [(4001, 1, "")], 31))
check("B7", "Same item twice in one borrowing rejected and rolled back",
      raises(DatabaseError, service.borrow, 345698, 1001, [(4001, 1, ""), (4001, 1, "")], 1)
      and service.get_item(4001).quantity_available == 15)

# ---- return + damage + replace ----
beaker_detail, tube_detail = borrowing.details
record, damage = service.return_item(beaker_detail.detail_id, 2002, quantity_returned=4,
                                     damaged_quantity=1, damage_assessment="1 unit shattered",
                                     status="partially returned")
check("R1", "Return with damage: good units back, damaged units held (45 + 4 = 49)",
      service.get_item(4002).quantity_available == 49 and damage is not None
      and record.status == "partially returned")
check("R2", "Return records which staff processed it", service.get_return_for_detail(beaker_detail.detail_id).staff_id == 2002)
check("R3", "Second return of the same line rejected",
      raises(ValueError, service.return_item, beaker_detail.detail_id, 2002, 5))
check("R4", "Returned + damaged more than borrowed rejected",
      raises(ValueError, service.return_item, tube_detail.detail_id, 1001, 8, 5, "cracked"))
check("R5", "Damage without description rejected",
      raises(ValueError, service.return_item, tube_detail.detail_id, 1001, 9, 1, ""))
service.return_item(tube_detail.detail_id, 1001, quantity_returned=10, status="completed")
check("R6", "Clean return: status Completed, stock restored (90 + 10 = 100)",
      service.get_return_for_detail(tube_detail.detail_id).status == "completed"
      and service.get_item(4003).quantity_available == 100)
service.replace_damage(damage.damage_id)
check("R7", "Replace damage: status Replaced and stock back to 50",
      service.get_damage(damage.damage_id).replacement_status == "Replaced"
      and service.get_item(4002).quantity_available == 50)
check("R9", "Status is free text: any wording the staff types is saved",
      service.return_item(service.borrow(127389, 3003, [(4005, 100, "sealed")], 1).details[0].detail_id,
                          3003, 0, status="consumed - used in experiment")[0].status
      == "consumed - used in experiment")
check("R8", "Replacing twice rejected", raises(ValueError, service.replace_damage, damage.damage_id))

# ---- overdue, update, delete rules ----
late = service.borrow(127389, 3003, [(4006, 2, "")], 1, today=date.today() - timedelta(days=5))
check("D1", "Overdue borrowing is detected",
      late.borrowing_id in [b.borrowing_id for b in service.list_overdue()])
check("D2", "Fully returned borrowing is not overdue",
      borrowing.borrowing_id not in [b.borrowing_id for b in service.list_overdue()])
service.update_due_date(late.borrowing_id, date.today() + timedelta(days=2))
check("D3", "Update: extending the due date removes the overdue flag", service.list_overdue() == [])
check("D4", "Cannot delete a borrowing that has returns",
      raises(ValueError, service.delete_borrowing, borrowing.borrowing_id))
service.delete_borrowing(late.borrowing_id)
check("D5", "Delete: cancelling a borrowing restores stock (pH meters back to 10)",
      service.get_borrowing(late.borrowing_id) is None and service.get_item(4006).quantity_available == 10)
check("D6", "Foreign key: cannot delete a category that still has items",
      raises(DatabaseError, service.delete_category, "GLS"))
check("D7", "Foreign key: cannot delete a student who has borrowings",
      raises(DatabaseError, service.delete_student, 345698))

db.close()
failed = [r for r in results if not r[2]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks passed.")
raise SystemExit(1 if failed else 0)