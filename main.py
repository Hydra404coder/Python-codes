# main.py

from manager import StudentManager

# Initialize the StudentManager with the data file.
manager = StudentManager("data.txt")

def menu():
    # Display the menu and handle user choices.
    while True:
        print("\n--- Student Records Management System ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. View Unique Courses")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            # Add Student
            roll = input("Enter Roll Number: ")
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")
            manager.add_student(roll, name, age, course)
            print("Student added successfully.")

        elif choice == "2":
            # View All Students
            students = manager.view_all_students()
            if students:
                for s in students:
                    print(s)
            else:
                print("No students found.")

        elif choice == "3":
            # Search Student
            roll = input("Enter Roll Number to search: ")
            student = manager.search_student(roll)
            if student:
                print(student)
            else:
                print("Student not found.")

        elif choice == "4":
            # Update Student
            roll = input("Enter Roll Number to update: ")
            name = input("Enter new Name (leave blank to skip): ")
            age = input("Enter new Age (leave blank to skip): ")
            course = input("Enter new Course (leave blank to skip): ")
            updated = manager.update_student(
                roll,
                name if name else None,
                int(age) if age else None,
                course if course else None
            )
            if updated:
                print("Student updated successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            # Delete Student
            roll = input("Enter Roll Number to delete: ")
            deleted = manager.delete_student(roll)
            if deleted:
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == "6":
            # View Unique Courses
            courses = manager.get_unique_courses()
            print("Unique Courses:", courses)

        elif choice == "7":
            # Exit
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()