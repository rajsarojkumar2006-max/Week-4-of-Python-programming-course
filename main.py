import pandas as pd

filtered_data = None

try:
    df = pd.read_csv("employees.csv")

except FileNotFoundError:
    print("employees.csv file not found!")

    data = {
        "EmployeeID": [101, 102, 103, 104, 105],
        "Name": ["Raj", "Amit", "Neha", "Karan", "Priya"],
        "Department": ["IT", "HR", "Finance", "IT", "Marketing"],
        "Salary": [50000, 45000, 60000, 55000, 48000]
    }

    df = pd.DataFrame(data)


while True:

    print("\n========== EMPLOYEE DATA ANALYSIS ==========")
    print("1. View Dataset")
    print("2. Average Salary")
    print("3. Department Count")
    print("4. Filter Employees")
    print("5. Export Results")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        print("\nEmployee Data")
        print(df)

    elif choice == "2":
        avg_salary = df["Salary"].mean()
        print("\nAverage Salary =", round(avg_salary, 2))

    elif choice == "3":
        print("\nDepartment Count")
        print(df["Department"].value_counts())

    elif choice == "4":
        salary_limit = int(input("Enter Salary Threshold: "))
        filtered_data = df[df["Salary"] > salary_limit]
        print(filtered_data)

    elif choice == "5":
        if filtered_data is not None:
            filtered_data.to_csv("filtered_employees.csv", index=False)
            print("Data exported to filtered_employees.csv")
        else:
            print("Filter data first!")

    elif choice == "6":
        print("Project Closed.")
        break

    else:
        print("Invalid Choice")
