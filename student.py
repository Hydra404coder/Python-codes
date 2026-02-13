# student.py

# Define the Student class to represent a student record.
class Student:
    def __init__(self, roll, name, age, course):
        # Initialize student attributes.
        self.roll = roll
        self.name = name
        self.age = age
        self.course = course

    def to_dict(self):
        # Convert the student object to a dictionary for easy storage.
        return {
            "roll": self.roll,
            "name": self.name,
            "age": self.age,
            "course": self.course
        }