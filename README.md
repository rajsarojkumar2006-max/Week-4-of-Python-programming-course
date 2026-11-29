# Week 4 Capstone Project - Employee Data Analysis

## Project Overview

This project was developed as part of Week 4 of the Python Programming Course.

The project loads employee data from a CSV file, performs analysis using Pandas, filters records based on salary, and exports the results to a new CSV file.

## Features

1. Load the employee dataset
2. Display employee records
3. Calculate the average salary
4. Count employees by department
5. Filter employees above a salary threshold
6. Export filtered data to CSV
7. Menu-driven application

## Technologies Used

- Python
- Pandas
- CSV files

## Dataset Structure

The employee dataset should contain the following columns:

| EmployeeID | Name | Department | Salary |
|---|---|---|---:|

Example:

```csv
EmployeeID,Name,Department,Salary
101,Raj,IT,50000
102,Amit,HR,45000
103,Neha,Finance,60000
```

## Project Structure

```text
Week-4-of-Python-programming-course/
├── README.md
├── employees.csv
└── employee_analysis.py
```

> File names may vary depending on the implementation.

## Getting Started

### Prerequisites

- Python 3
- Pandas

Install Pandas with:

```bash
pip install pandas
```

### Run the Application

1. Clone the repository:

```bash
git clone https://github.com/rajsarojkumar2006-max/Week-4-of-Python-programming-course.git
```

2. Enter the project directory:

```bash
cd Week-4-of-Python-programming-course
```

3. Run the Python script:

```bash
python employee_analysis.py
```

## Sample Output

```text
========== EMPLOYEE DATA ANALYSIS ==========

1. View Dataset
2. Average Salary
3. Department Count
4. Filter Employees
5. Export Results
6. Exit

Enter Choice: 2

Average Salary = 51666.67
```

## Learning Outcomes

- Data analysis using Pandas
- CSV file handling
- Data filtering
- Data processing
- Exporting results

## Author

**Raj Saroj**  
BSc Data Science Student
