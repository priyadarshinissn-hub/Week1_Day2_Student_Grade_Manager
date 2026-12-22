
# Student Grade Manager
# ! 
# Function to calculate grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Function to add student

students = {}

def add_student():

    name = input("Enter student name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    # Check whether student already exists
    if name.casefold() in students:
        print(f"Student {name} already exists.")
        print("Please enter the name with initial.")
        return

    try:
        mark = int(input("Enter student mark (0-100): "))

        if mark < 0 or mark > 100:
            print("Invalid mark! Enter between 0 and 100.")
            return

        grade = get_grade(mark)

        students[name.casefold()] = {
            "name": name,
            "mark": mark,
            "grade": grade
        }

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter a number.")


# Function to display results
def show_results():

    if len(students) == 0:
        print("No student records available!")
        return

    print(f"{'Name':<15} {'Mark':<10} {'Grade':<10}")
    print("-" * 35)

    marks = []

    for student in students.values():

        print(f"{student['name']:<15} "
              f"{student['mark']:<10} "
              f"{student['grade']:<10}")

        marks.append(student["mark"])

    average = sum(marks) / len(marks)

    print("-" * 35)
    print(f"Average: {average:.1f}")
    print(f"Highest: {max(marks)}")
    print(f"Lowest: {min(marks)}")


# Main menu
while True:

    print("\n--- Student Grade Manager ---")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Exiting Student Grade Manager. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
