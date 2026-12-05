Student Performance and Attendance Dashboard
Project Overview
This project analyzes student academic performance and attendance using Python, Oracle SQL, PL/SQL and Power BI.

Technologies Used
Python
Pandas
NumPy
Oracle SQL
PL/SQL
Power BI
Main Features
Student performance analysis
Attendance monitoring
Automatic grade calculation
Student ranking
Subject-wise performance
Department-wise analysis
Pass percentage calculation
Topper identification
Low attendance detection
Project Execution
Install dependencies:

pip install -r requirements.txt

Generate sample datasets:

python src/generate_data.py

Run analysis:

python src/main.py

Run tests:

python -m unittest discover -s tests -v

Database
Execute SQL files in the following order:

01_create_tables.sql
Import CSV data
04_grade_procedure.sql
02_analysis_queries.sql
03_create_views.sql
Dashboard
The Power BI dashboard presents student results, attendance and academic performance.

Dataset
The included dataset is synthetic and generated for demonstration.

Author
Vinit kumar maddheshiya
