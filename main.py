from calculator import (
    GRADE_POINTS,
    calculate_overall_cgpa,
    calculate_semester_gpa,
    load_data,
    required_gpa_for_target,
    save_data,
)


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid number! Please enter a whole number.")


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value > 0:
                return value
            print("Please enter a value greater than 0.")
        except ValueError:
            print("Invalid number! Please enter a valid number (e.g., 4 or 1.5).")


def add_semester(data):
    while True:
        sem_name = input("\nEnter semester name (e.g., Sem 1): ").strip()
        if sem_name:
            break
        print("Semester name cannot be empty.")

    num_courses = get_positive_int("How many courses in this semester? ")

    courses = []
    for i in range(num_courses):
        print(f"\n--- Course {i + 1} ---")
        while True:
            name = input("Course name: ").strip()
            if name:
                break
            print("Course name cannot be empty.")

        credits = get_positive_float("Credits (e.g., 4, 3, 2, 1.5): ")

        while True:
            grade = input("Grade (S, A, B, C, D, E, F, N): ").strip().upper()
            if grade in GRADE_POINTS:
                break
            print("Invalid grade! Please enter S, A, B, C, D, E, F, or N.")

        courses.append({"name": name, "credits": credits, "grade": grade})

    data[sem_name] = courses
    save_data(data)
    gpa = calculate_semester_gpa(courses)
    print(f"\nSaved {sem_name}! Semester GPA: {gpa}")


def view_summary(data):
    if not data:
        print("\nNo semesters saved yet.")
        return

    print("\n=== Your Academic Summary ===")
    for sem_name, courses in data.items():
        gpa = calculate_semester_gpa(courses)
        sem_credits = sum(c["credits"] for c in courses)
        print(f"\n{sem_name} | GPA: {gpa} | Credits: {sem_credits}")
        for c in courses:
            print(f"  - {c['name']}: {c['grade']} ({c['credits']} cr)")

    cgpa, total_credits = calculate_overall_cgpa(data)
    print(f"\nOverall CGPA: {cgpa} | Total Credits: {total_credits}")


def simulate_target(data):
    cgpa, completed_credits = calculate_overall_cgpa(data)
    print(f"\nCurrent CGPA: {cgpa} ({completed_credits} credits completed)")

    next_credits = get_positive_float("Credits you are taking next semester (e.g., 22): ")
    while True:
        target_cgpa = get_positive_float("Target CGPA you want to reach (e.g., 8.5 or 9.0): ")
        if target_cgpa <= 10.0:
            break
        print("Target CGPA cannot exceed 10.0.")

    needed = required_gpa_for_target(
        cgpa, completed_credits, next_credits, target_cgpa
    )

    if needed > 10.0:
        print(f"\nYou would need a {needed} GPA—not possible in one semester, aim across 2 semesters!")
    elif needed <= 0:
        print(f"\nYou already beat {target_cgpa} even with minimum passing grades!")
    else:
        print(f"\nYou need a minimum GPA of {needed} next semester to hit {target_cgpa} CGPA.")


def main():
    data = load_data()

    while True:
        print("\n--- VIT FFCS & CGPA Target Planner ---")
        print("1. Add / Update a Semester")
        print("2. View GPA & Overall CGPA")
        print("3. Target CGPA Simulator")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_semester(data)
        elif choice == "2":
            view_summary(data)
        elif choice == "3":
            simulate_target(data)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
    