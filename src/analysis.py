
import pandas as pd
import json
from pathlib import Path

from config import PASS_MARK, LOW_ATTENDANCE, GRADE_RULES

BASE = Path(__file__).resolve().parents[1]
OUTPUT = BASE / "output"


def calculate_grade(row):

    if row["exam_status"] == "ABSENT":
        return "AB"

    percentage = row["marks_percentage"]

    for cutoff, grade in GRADE_RULES:
        if percentage >= cutoff:
            return grade

    return "F"


def analyze_data(df):

    OUTPUT.mkdir(exist_ok=True)

    df["exam_status"] = (
        df["exam_status"].fillna("PRESENT").str.upper()
    )

    df.loc[
        df["exam_status"] == "ABSENT",
        "marks_obtained"
    ] = 0

    df["grade"] = df.apply(calculate_grade, axis=1)

    df["pass_status"] = df.apply(
        lambda r: "PASS"
        if r["exam_status"] != "ABSENT"
        and r["marks_percentage"] >= PASS_MARK
        else "FAIL",
        axis=1
    )

    df["attendance_status"] = df[
        "attendance_percentage"
    ].apply(
        lambda x: "LOW ATTENDANCE"
        if x < LOW_ATTENDANCE else "GOOD ATTENDANCE"
    )

    # Student-wise summary
    summary = df.groupby(
        ["student_id", "student_name", "department", "semester"]
    ).agg(
        total_marks=("marks_obtained", "sum"),
        maximum_marks=("max_marks", "sum"),
        average_attendance=("attendance_percentage", "mean"),
        failed_subjects=(
            "pass_status",
            lambda x: (x == "FAIL").sum()
        )
    ).reset_index()

    summary["overall_percentage"] = (
        100 * summary["total_marks"] /
        summary["maximum_marks"]
    )

    summary["rank"] = summary[
        "overall_percentage"
    ].rank(method="min", ascending=False).astype(int)

    summary["overall_status"] = summary[
        "failed_subjects"
    ].apply(lambda x: "PASS" if x == 0 else "FAIL")

    # Subject-wise performance
    subject_summary = df.groupby(
        "subject_name"
    ).agg(
        average_marks=("marks_percentage", "mean"),
        pass_count=("pass_status",
                    lambda x: (x == "PASS").sum()),
        student_count=("student_id", "nunique")
    ).reset_index()

    subject_summary["pass_rate"] = (
        100 * subject_summary["pass_count"] /
        subject_summary["student_count"]
    )

    # Low attendance records
    low_attendance = df[
        df["attendance_percentage"] < LOW_ATTENDANCE
    ]

    # Save reports
    df.to_csv(
        OUTPUT / "student_subject_results.csv",
        index=False
    )

    summary.to_csv(
        OUTPUT / "student_summary.csv",
        index=False
    )

    subject_summary.to_csv(
        OUTPUT / "subject_summary.csv",
        index=False
    )

    low_attendance.to_csv(
        OUTPUT / "low_attendance.csv",
        index=False
    )

    # KPIs
    total_students = summary["student_id"].nunique()

    passed = (
        summary["overall_status"] == "PASS"
    ).sum()

    topper = summary.sort_values(
        "overall_percentage",
        ascending=False
    ).iloc[0]

    kpis = {
        "total_students": int(total_students),
        "average_percentage": round(
            summary["overall_percentage"].mean(), 2
        ),
        "pass_rate": round(
            100 * passed / total_students, 2
        ),
        "average_attendance": round(
            df["attendance_percentage"].mean(), 2
        ),
        "topper_name": str(topper["student_name"]),
        "topper_percentage": round(
            float(topper["overall_percentage"]), 2
        ),
        "low_attendance_records": int(len(low_attendance))
    }

    with open(
        OUTPUT / "kpi_report.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(kpis, file, indent=4)

    print("\nSTUDENT PERFORMANCE ANALYSIS")
    print("----------------------------")

    for key, value in kpis.items():
        print(key, ":", value)

    print("\nAnalysis completed successfully!")

    return summary, df