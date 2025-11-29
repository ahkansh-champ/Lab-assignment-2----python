"""
GradeBook Analyzer - Mini Project
Name: Ansh Khan
Date: 28 Nov 2025
Course: Programming for Problem Solving Using Python
Assignment: Analysing and Reporting Student Grades
"""

import csv
import statistics

# TASK 1 — PROJECT SETUP & WELCOME MENU

def show_menu():
    print("     GRADEBOOK ANALYZER CLI     ")
    print("1. Enter student data manually")
    print("2. Load data from CSV file")
    print("3. Exit")


# TASK 2 — DATA ENTRY OR CSV IMPORT

def manual_input():
    marks = {}
    n = int(input("Enter number of students: "))

    for i in range(n):
        name = input(f"Enter name of student {i+1}: ").strip()
        score = float(input(f"Enter marks of {name}: "))
        marks[name] = score

    return marks


def load_from_csv():
    marks = {}
    filename = input("Enter CSV filename (with .csv extension): ")

    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                name, score = row
                marks[name] = float(score)

        print("CSV loaded successfully!")
    except:
        print("Error: Unable to load file. Make sure it exists.")

    return marks

# TASK 3 — STATISTICAL FUNCTIONS

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    name = max(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]

def find_min_score(marks_dict):
    name = min(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]

# TASK 4 — GRADE ASSIGNMENT

def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades


def count_grade_distribution(grades_dict):
    distribution = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades_dict.values():
        distribution[g] += 1
    return distribution

# TASK 5 — PASS / FAIL (LIST COMPREHENSION)

def pass_fail_list(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed

# TASK 6 — RESULTS TABLE + USER LOOP

def print_table(marks_dict, grades_dict):

    print(" Name\t\tMarks\tGrade")


    for name, marks in marks_dict.items():
        print(f"{name:<15} {marks:<10} {grades_dict[name]}")


def export_to_csv(marks_dict, grades_dict):
    filename = "gradebook_output.csv"
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Grade"])

        for name in marks_dict:
            writer.writerow([name, marks_dict[name], grades_dict[name]])

    print(f"\nFinal table exported to {filename}")

                        # MAIN LOOP

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            marks = manual_input()
        elif choice == "2":
            marks = load_from_csv()
        elif choice == "3":
            print("Exiting... Thank you for using GradeBook Analyzer!")
            break
        else:
            print("Invalid choice. Try again.")
            continue

        if not marks:
            print("No data available. Try again.")
            continue

        # Run functions
        avg = calculate_average(marks)
        med = calculate_median(marks)
        max_name, max_score = find_max_score(marks)
        min_name, min_score = find_min_score(marks)

        grades = assign_grades(marks)
        distribution = count_grade_distribution(grades)
        passed, failed = pass_fail_list(marks)

        # Display summary
        print("\n=== SUMMARY REPORT ===")
        print(f"Average Score: {avg:.2f}")
        print(f"Median Score: {med:.2f}")
        print(f"Highest Score: {max_name} ({max_score})")
        print(f"Lowest Score: {min_name} ({min_score})")

        print("\nGrade Distribution:")
        for g, count in distribution.items():
            print(f"{g}: {count}")

        print("\nPass Students:", passed)
        print("Fail Students:", failed)

        # Table
        print_table(marks, grades)

        # Export option
        exp = input("\nDownload results as CSV? (y/n): ")
        if exp.lower() == "y":
            export_to_csv(marks, grades)


if __name__ == "__main__":
    main()
