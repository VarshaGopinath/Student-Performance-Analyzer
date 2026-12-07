"""
Student Performance Analyzer
A beginner-friendly Python CLI project for analyzing student marks.
"""

PASS_MARK = 40
MAX_MARK = 100

def get_mark(subject):
    """Read and validate a mark between 0 and 100."""
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= MAX_MARK:
                return mark
            print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_grade(average):
    """Assign a grade based on the student's average."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= PASS_MARK:
        return "E"
    else:
        return "F"

def create_student_report():
    """Collect student details, calculate results, and print a report."""
    print("\n=== Student Performance Analyzer ===")
    name = input("Enter student name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    try:
        number_of_subjects = int(input("Enter number of subjects: "))
        if number_of_subjects <= 0:
            print("Number of subjects must be at least 1.")
            return
    except ValueError:
        print("Please enter a valid whole number.")
        return

    marks = {}
    for number in range(1, number_of_subjects + 1):
        subject = input(f"Enter subject {number} name: ").strip()
        while not subject:
            print("Subject name cannot be empty.")
            subject = input(f"Enter subject {number} name: ").strip()
        marks[subject] = get_mark(subject)

    total = sum(marks.values())
    average = total / len(marks)
    failed_subjects = [subject for subject, mark in marks.items() if mark < PASS_MARK]
    status = "PASS" if not failed_subjects else "FAIL"
    grade = calculate_grade(average) if status == "PASS" else "F"

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "status": status,
        "failed_subjects": failed_subjects
    }

    print("\n========== PERFORMANCE REPORT ==========")
    print(f"Student Name : {student['name']}")
    print("-" * 42)
    for subject, mark in student["marks"].items():
        print(f"{subject:<25} {mark:>6.1f}/100")
    print("-" * 42)
    print(f"Total Marks  : {student['total']:.1f}/{len(marks) * MAX_MARK}")
    print(f"Average      : {student['average']:.2f}%")
    print(f"Grade        : {student['grade']}")
    print(f"Result       : {student['status']}")
    if student["failed_subjects"]:
        print("Failed in    : " + ", ".join(student["failed_subjects"]))
    print("=" * 42)

def main():
    """Run the application and allow multiple student reports."""
    while True:
        create_student_report()
        again = input("\nAnalyze another student? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using Student Performance Analyzer!")
            break

if __name__ == "__main__":
    main()
