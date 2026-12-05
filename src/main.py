
from data_cleaning import load_datasets, clean_data
from analysis import analyze_data


def main():

    print("STUDENT PERFORMANCE DASHBOARD")
    print("==============================")

    print("\nLoading datasets...")

    students, marks, attendance = load_datasets()

    print("Datasets loaded successfully!")

    print("\nCleaning and merging data...")

    merged = clean_data(
        students,
        marks,
        attendance
    )

    print("Data cleaning completed!")

    print("\nPerforming analysis...")

    summary, results = analyze_data(merged)

    print("\nTop 10 Students:")

    print(
        summary.sort_values(
            "rank"
        ).head(10)[
            ["student_name", "department",
             "overall_percentage", "rank"]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()