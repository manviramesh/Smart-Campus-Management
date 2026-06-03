import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ====================== LAB 1: Student Registration & Grade Evaluation ======================
def student_registration():
    print("\n--- Student Registration & Grade Evaluation ---")
    student_name = input("Enter student name: ").strip()
    if not student_name:
        print("Name cannot be empty!")
        return

    try:
        score = float(input("Enter exam score (0-100): "))
        if score < 0 or score > 100:
            print("Score must be between 0 and 100!")
            return
    except ValueError:
        print("Invalid score! Please enter a number.")
        return

    if score >= 90:
        grade, remark = "A", "Excellent"
    elif score >= 75:
        grade, remark = "B", "Very Good"
    elif score >= 60:
        grade, remark = "C", "Good"
    elif score >= 40:
        grade, remark = "D", "Average"
    else:
        grade, remark = "F", "Needs Improvement"

    print("\n--- Student Report ---")
    print(f"Name     : {student_name}")
    print(f"Score    : {score}")
    print(f"Grade    : {grade}")
    print(f"Remark   : {remark}")


# ====================== LAB 2: Course Enrollment Management ======================
def course_enrollment():
    print("\n--- Course Enrollment Management ---")
    courses = []
    max_courses = 5

    while len(courses) < max_courses:
        course_name = input(f"Enter course name {len(courses)+1}/{max_courses} (or 'done' to finish): ").strip()
        if course_name.lower() == 'done':
            break
        if not course_name:
            print("Course name cannot be empty! Skipping...")
            continue

        credits_input = input("Enter credit value: ").strip()
        if not credits_input.isdigit():
            print("Invalid credit! Skipping entry...")
            continue

        credits = int(credits_input)
        if credits <= 0:
            print("Credit must be positive! Skipping...")
            continue

        courses.append((course_name, credits))
        print(f"Course '{course_name}' with {credits} credits added.\n")

    print("\n--- Enrollment Report ---")
    if not courses:
        print("No courses enrolled.")
    else:
        for course, credit in courses:
            print(f"Course: {course} | Credits: {credit}")
        print(f"Total Courses Enrolled: {len(courses)}")


# ====================== LAB 3: Student Records using Data Structures ======================
def student_records_management():
    print("\n--- Student Records Management ---")
    students = [
        {"name": "Priya", "age": 20, "grades": [85, 90, 78]},
        {"name": "Rahul", "age": 21, "grades": [72, 88, 91]},
        {"name": "Anita", "age": 19, "grades": [95, 89, 92]}
    ]

    print("=== Student Records ===")
    for student in students:
        print(f"Name : {student['name']}")
        print(f"Age  : {student['age']}")
        print(f"Grades: {student['grades']}")
        print("-" * 30)

    # Event Analysis using Sets
    event_A = {"Priya", "Rahul", "Anita", "Kiran"}
    event_B = {"Rahul", "Anita", "Sneha"}

    print("\n=== Event Participation Analysis ===")
    print("Common Participants :", event_A & event_B)
    print("All Participants    :", event_A | event_B)
    print("Only Event A        :", event_A - event_B)


# ====================== LAB 4: Sorting & Searching ======================
def sorting_searching():
    print("\n--- Sorting & Searching Student IDs ---")
    student_ids = [105, 102, 110, 108, 101, 115]
    print("Original IDs:", student_ids)

    # Bubble Sort
    ids1 = student_ids[:]
    for i in range(len(ids1)):
        for j in range(len(ids1) - i - 1):
            if ids1[j] > ids1[j + 1]:
                ids1[j], ids1[j + 1] = ids1[j + 1], ids1[j]
    print("Sorted (Bubble Sort) :", ids1)

    # Linear Search
    try:
        target = int(input("Enter Student ID to search: "))
        index = ids1.index(target)
        print(f"ID {target} found at index {index}")
    except ValueError:
        print("ID not found or invalid input!")


# ====================== LAB 5: Fee Calculation ======================
def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    return tuition_fee + hostel_fee + transportation_fee

def fee_calculation():
    print("\n--- Fee Calculation ---")
    try:
        tuition = int(input("Enter Tuition Fee: ") or 0)
        hostel = int(input("Enter Hostel Fee (0 if none): ") or 0)
        transport = int(input("Enter Transport Fee (0 if none): ") or 0)

        print(f"\nTotal Fee (Tuition only)          : {calculate_fee(tuition)}")
        print(f"Total Fee (Tuition + Hostel)      : {calculate_fee(tuition, hostel)}")
        print(f"Total Fee (All)                   : {calculate_fee(tuition, hostel, transport)}")
    except ValueError:
        print("Please enter valid numeric amounts for fees.")

# ====================== LAB 6: File Handling ======================
def file_management():
    print("\n--- File Management (Academic Records) ---")
    filename = "student_records.txt"

    try:
        num_students = int(input("Enter number of students: "))

        with open(filename, "w") as file:
            file.write("ID,Name,Math,Science,English\n")

            for i in range(num_students):
                print(f"\nEnter details for Student {i+1}")

                student_id = input("Enter Student ID: ").strip()
                name = input("Enter Student Name: ").strip()

                while True:
                    try:
                        math = int(input("Enter Math Marks: "))
                        science = int(input("Enter Science Marks: "))
                        english = int(input("Enter English Marks: "))

                        if (0 <= math <= 100 and
                            0 <= science <= 100 and
                            0 <= english <= 100):
                            break
                        else:
                            print("Marks should be between 0 and 100.")
                    except ValueError:
                        print("Invalid input! Enter numeric marks.")

                file.write(
                    f"{student_id},{name},{math},{science},{english}\n"
                )

        print("\nStudent records written successfully.")

        with open(filename, "r") as file:
            records = file.readlines()

        print("\n--- Stored Records ---")
        for record in records:
            print(record.strip())

        total_students = len(records) - 1

        if total_students > 0:
            math_total = 0
            science_total = 0
            english_total = 0

            for record in records[1:]:
                data = record.strip().split(",")

                math_total += int(data[2])
                science_total += int(data[3])
                english_total += int(data[4])

            print("\n--- Academic Report ---")
            print("Total Students :", total_students)
            print("Average Math Marks    :", round(math_total / total_students, 2))
            print("Average Science Marks :", round(science_total / total_students, 2))
            print("Average English Marks :", round(english_total / total_students, 2))

    except ValueError:
        print("Invalid input! Please enter numeric values.")
    except Exception as e:
        print(f"Error: {e}")


# ====================== LAB 7: Directory Scanning ======================
class MissingFileOrFolderError(Exception):
    pass

def scan_directory(path):
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Invalid directory path: {path}")

        print(f"\nScanning directory: {path}\n")
        isEmpty = True
        for root, dirs, files in os.walk(path):
            isEmpty = False
            level = root.replace(path, "").count(os.sep)
            indent = " " * 4 * level
            print(f"{indent}{os.path.basename(root)}/")
            sub_indent = " " * 4 * (level + 1)
            for f in files:
                print(f"{sub_indent}{f}")

        if isEmpty:
            raise MissingFileOrFolderError(f"Target path layout is non-scannable or empty: {path}")

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except MissingFileOrFolderError as e:
        print(f"Custom Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")


def directory_scanning():
    print("\n--- Directory Scanning ---")
    path = input("Enter directory path to scan (e.g., . or /path/to/folder): ").strip()
    scan_directory(path)


# ====================== LAB 8: Performance Analytics ======================
def performance_analytics():
    print("\n--- Student Performance Analytics ---")

    try:
        filename = "student_records.txt"

        if not os.path.exists(filename):
            print("No student records found! Please run Lab 6 first.")
            return

        df = pd.read_csv(filename)

        print("\n--- Student Records ---")
        print(df)

        print("\n--- Statistical Summary ---")
        print(df[["Math", "Science", "English"]].describe())

        scores = df[["Math", "Science", "English"]].to_numpy()

        mean_scores = np.mean(scores, axis=0)
        median_scores = np.median(scores, axis=0)

        print("\n--- Mean Scores ---")
        print(f"Math    : {mean_scores[0]:.2f}")
        print(f"Science : {mean_scores[1]:.2f}")
        print(f"English : {mean_scores[2]:.2f}")

        print("\n--- Median Scores ---")
        print(f"Math    : {median_scores[0]:.2f}")
        print(f"Science : {median_scores[1]:.2f}")
        print(f"English : {median_scores[2]:.2f}")

        print("\n--- Top Performers ---")
        print("Math    :", df.loc[df["Math"].idxmax(), "Name"])
        print("Science :", df.loc[df["Science"].idxmax(), "Name"])
        print("English :", df.loc[df["English"].idxmax(), "Name"])

        # Total score of each student
        df["Total"] = (
            df["Math"] +
            df["Science"] +
            df["English"]
        )

        top_student = df.loc[df["Total"].idxmax()]

        print("\n--- Overall Top Performer ---")
        print(
            f"{top_student['Name']} "
            f"(Total Marks = {top_student['Total']})"
        )

        subjects = ["Math", "Science", "English"]

        plt.figure(figsize=(12, 5))

        # Graph 1: Average Scores per Subject
        plt.subplot(1, 2, 1)
        plt.bar(subjects, mean_scores,
                color=['blue', 'green', 'orange'])
        plt.title("Average Scores per Subject")
        plt.ylabel("Marks")
        plt.ylim(0, 100)

        # Graph 2: Student-wise Performance
        plt.subplot(1, 2, 2)

        x = np.arange(len(df))
        width = 0.25

        plt.bar(x - width, df["Math"], width, label="Math")
        plt.bar(x, df["Science"], width, label="Science")
        plt.bar(x + width, df["English"], width, label="English")

        plt.xticks(x, df["Name"])
        plt.ylabel("Marks")
        plt.title("Student-wise Performance")
        plt.legend()

        plt.tight_layout()
        plt.show()

    except Exception as e:
        print(f"Error in analytics: {e}")


# ====================== MAIN DASHBOARD ======================
def main():
    print("Welcome to Smart Campus Information System ")
    while True:
        print("\n" + "="*60)
        print("MAIN MENU")
        print("="*60)
        print("1. Student Registration & Grade Evaluation")
        print("2. Course Enrollment Management")
        print("3. Student Records Management")
        print("4. Sorting & Searching Student IDs")
        print("5. Fee Calculation")
        print("6. File Management (Academic Records)")
        print("7. Directory Scanning")
        print("8. Performance Analytics (NumPy/Pandas/Matplotlib)")
        print("0. Exit")
        print("="*60)

        choice = input("\nEnter your choice (0-8): ").strip()

        if choice == '1':
            student_registration()
        elif choice == '2':
            course_enrollment()
        elif choice == '3':
            student_records_management()
        elif choice == '4':
            sorting_searching()
        elif choice == '5':
            fee_calculation()
        elif choice == '6':
            file_management()
        elif choice == '7':
            directory_scanning()
        elif choice == '8':
            performance_analytics()
        elif choice == '0':
            print("Thank you for using Smart Campus System. Goodbye! ")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
