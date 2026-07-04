#a. Create a class named student. Attributes:- Name, Matric Number, Department, Level, CGPA
# Methods:- display_information(), calculate_class()

class Student:
    def __init__(self, name, matric_no, department, level, cgpa):
        self.name = name
        self.matric_no = matric_no
        self.department = department
        self.level = level
        self.cgpa = cgpa

    def calcuate_class(self):
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa <= 4.49:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa <= 3.49:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa <= 2.39:
            return "Third Class"
        else:
            return "Pass"
    
    def display_information(self):
        print(f"Name: {self.name}")
        print(f"Matric Number: {self.matric_no}")
        print(f"Department: {self.department}")
        print(f"Level: {self.level}")
        print(f"CGPA: {self.cgpa}")
        print(f"Class Degree: {self.calcuate_class()}")

students = [
    Student("John Ibrahim", "DSA/2024/1068", "Data Science", 200, 4.85),
    Student("Samuel Sadiq", "STA/2024/1056", "Statistics", 200, 4.70),
    Student("Dammy Joseph", "CSC/2024/1045", "Computer Science", 300, 3.42),
    Student("Victor Daniel", "MTH/2024/1095", "Matematics", 300, 2.40),
    Student("Charles Aka", "GPY/2024/10356", "Geo Physics", 300, 1.30),
]

for Student in students:
    Student.display_information()