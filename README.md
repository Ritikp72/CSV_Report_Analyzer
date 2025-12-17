CSV Report Analyzer
Overview

This Python project reads a CSV file containing employee work data and generates a summary payroll report. It automates data processing and reporting, demonstrating real-world skills in file handling, CSV processing, and basic data analysis.

Features

Reads CSV files with employee data (Name, Hours, Rate)

Handles missing or incomplete rows gracefully

Calculates:

Total employees

Total hours worked

Average hourly rate

Total payroll cost

Writes a formatted report to report1.txt

Modular design with clean, reusable functions:

read_csv()

analyze_payroll()

write_report()

main()

Handles missing CSV files with proper error messages

Getting Started
Prerequisites

Python 3.x installed

Basic knowledge of Python and CSV files

Input File Format

The CSV file should follow this structure:

Name;Hours;Rate
Alex;40;15
Sam;35;18
Ritik;42;20


Note: This project uses ; as the delimiter.

How to Run

Place the Python script (.py) and CSV file in the same folder (or provide full path).

Open a terminal or Git Bash in the project folder.

Run the script:

python CSV_Report_Analyzer.py


Enter the CSV file path when prompted.

The script will generate a report named report1.txt in the same folder.

Sample Output (report1.txt)
Total Employees: 3
Total hours worked: 117
Average Hourly rate: 17.67
Total payroll cost: 2010
