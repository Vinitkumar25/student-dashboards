
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"


def load_datasets():
    students = pd.read_csv(DATA_DIR / "students.csv")
    marks = pd.read_csv(DATA_DIR / "marks.csv")
    attendance = pd.read_csv(DATA_DIR / "attendance.csv")

    return students, marks, attendance


def clean_data(students, marks, attendance):

    # Remove duplicate records
    students = students.drop_duplicates(
        subset=["student_id"]
    )

    marks = marks.drop_duplicates(
        subset=["student_id", "subject_code"]
    )

    attendance = attendance.drop_duplicates(
        subset=["student_id", "subject_code"]
    )

    # Handle missing values
    marks["marks_obtained"] = pd.to_numeric(
        marks["marks_obtained"], errors="coerce"
    ).fillna(0)

    marks["max_marks"] = pd.to_numeric(
        marks["max_marks"], errors="coerce"
    ).fillna(100)

    attendance["total_classes"] = pd.to_numeric(
        attendance["total_classes"], errors="coerce"
    ).fillna(0)

    attendance["attended_classes"] = pd.to_numeric(
        attendance["attended_classes"], errors="coerce"
    ).fillna(0)

    # Handle invalid values
    marks["marks_obtained"] = marks["marks_obtained"].clip(lower=0)
    marks["max_marks"] = marks["max_marks"].clip(lower=1)

    marks["marks_obtained"] = np.minimum(
        marks["marks_obtained"], marks["max_marks"]
    )

    attendance["total_classes"] = attendance[
        "total_classes"
    ].clip(lower=0)

    attendance["attended_classes"] = attendance[
        "attended_classes"
    ].clip(lower=0)

    attendance["attended_classes"] = np.minimum(
        attendance["attended_classes"],
        attendance["total_classes"]
    )

    # Merge marks and attendance
    merged = pd.merge(
        marks,
        attendance,
        on=["student_id", "subject_code"],
        how="left"
    )

    # Merge student details
    merged = pd.merge(
        merged,
        students,
        on="student_id",
        how="left"
    )

    # Calculate percentages
    merged["attendance_percentage"] = np.where(
        merged["total_classes"] > 0,
        100 * merged["attended_classes"] /
        merged["total_classes"],
        0
    )

    merged["marks_percentage"] = (
        100 * merged["marks_obtained"] /
        merged["max_marks"]
    )

    return merged