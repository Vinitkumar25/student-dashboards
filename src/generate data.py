
import pandas as pd
import random
from pathlib import Path

random.seed(42)

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)

first_names = [
    "Aarav", "Vivaan", "Aditya", "Arjun",
    "Ananya", "Diya", "Riya", "Kavya"
]

last_names = [
    "Sharma", "Verma", "Gupta", "Singh",
    "Kumar", "Jain", "Mishra"
]

departments = ["CSE", "ECE", "IT", "ME", "CE"]

subjects = [
    ("MAT101", "Mathematics"),
    ("PHY101", "Physics"),
    ("CSE101", "Programming"),
    ("ENG101", "Communication Skills"),
    ("EEE101", "Electrical Engineering")
]

students = []
marks = []
attendance = []

for i in range(1, 501):

    sid = f"STU{i:04d}"

    students.append({
        "student_id": sid,
        "student_name": random.choice(first_names)
        + " " + random.choice(last_names),
        "department": departments[(i - 1) % 5],
        "semester": random.randint(1, 6)
    })

    for code, subject in subjects:

        score = random.randint(25, 100)
        status = "PRESENT"

        # Test absent examination records
        if i % 47 == 0 and code == "PHY101":
            score = 0
            status = "ABSENT"

        marks.append({
            "student_id": sid,
            "subject_code": code,
            "subject_name": subject,
            "marks_obtained": score,
            "max_marks": 100,
            "exam_status": status
        })

        total = 40
        attended = random.randint(20, 40)

        # Test low attendance
        if i % 13 == 0 and code == "CSE101":
            attended = 25

        attendance.append({
            "student_id": sid,
            "subject_code": code,
            "total_classes": total,
            "attended_classes": attended
        })

pd.DataFrame(students).to_csv(
    DATA / "students.csv", index=False
)

pd.DataFrame(marks).to_csv(
    DATA / "marks.csv", index=False
)

pd.DataFrame(attendance).to_csv(
    DATA / "attendance.csv", index=False
)

print("All datasets generated successfully!")
print("Students:", len(students))
print("Marks:", len(marks))
print("Attendance:", len(attendance))