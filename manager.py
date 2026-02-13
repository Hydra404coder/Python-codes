# manager.py

import json
from student import Student

# Define the StudentManager class to handle all student operations.
class StudentManager:
    def __init__(self, filename):
        # Initialize with the filename for data storage.
        self.filename = filename
        self.students = []  # List to store student dictionaries.
        self.courses = set()  # Set to store unique course names.
        self.load_data()  # Load data from file at startup.

    def load_data(self):
        # Load student data from the file.
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.students = data
                self.courses = {student["course"] for student in self.students}
        except (FileNotFoundError, json.JSONDecodeError):
            # If file doesn't exist or is empty, start with empty data.
            self.students = []
            self.courses = set()

    def save_data(self):
        # Save all student data to the file.
        with open(self.filename, "w") as f:
            json.dump(self.students, f, indent=4)

    def add_student(self, roll, name, age, course):
        # Add a new student record.
        student = Student(roll, name, age, course)
        self.students.append(student.to_dict())
        self.courses.add(course)
        self.save_data()

    def view_all_students(self):
        # Return all student records.
        return self.students

    def search_student(self, roll):
        # Search for a student by roll number.
        for student in self.students:
            if student["roll"] == roll:
                return student
        return None

    def update_student(self, roll, name=None, age=None, course=None):
        # Update student details by roll number.
        for student in self.students:
            if student["roll"] == roll:
                if name:
                    student["name"] = name
                if age:
                    student["age"] = age
                if course:
                    self.courses.discard(student["course"])
                    student["course"] = course
                    self.courses.add(course)
                self.save_data()
                return True
        return False

    def delete_student(self, roll):
        # Delete a student by roll number.
        for i, student in enumerate(self.students):
            if student["roll"] == roll:
                self.courses.discard(student["course"])
                del self.students[i]
                self.save_data()
                return True
        return False

    def get_unique_courses(self):
        # Return the set of unique courses.
        return self.courses