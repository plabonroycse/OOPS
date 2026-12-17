# Parent Class
class Student:

    def __init__(self, name, dept):
        self.name = name
        self.dept = dept

    # Common method for all students
    def student_information(self):
        return f"Name: {self.name}, Department: {self.dept}"

    # Common method that will be overridden
    def student_role(self):
        return "I am a general student."


# Child Class 1
class Undergraduate(Student):

    def __init__(self, name, dept, semester):

        # Calling Parent Class Constructor
        super().__init__(name, dept)

        self.semester = semester

    # Method Overriding
    def student_role(self):
        return f"I am an Undergraduate student in semester {self.semester}."


# Child Class 2
class Postgraduate(Student):

    def __init__(self, name, dept, research_topic):

        # Calling Parent Class Constructor
        super().__init__(name, dept)

        self.research_topic = research_topic

    # Method Overriding
    def student_role(self):
        return f"I am a Postgraduate student researching {self.research_topic}."


# Child Class 3
class PhDStudent(Student):

    def __init__(self, name, dept, research_area):

        # Calling Parent Class Constructor
        super().__init__(name, dept)

        self.research_area = research_area

    # Method Overriding
    def student_role(self):
        return f"I am a PhD student researching {self.research_area}."


# Creating Objects
student1 = Undergraduate("Ankan", "CSE", 5)
student2 = Postgraduate("Rahim", "EEE", "Machine Learning")
student3 = PhDStudent("Karim", "CSE", "Computer Vision")


# Storing all objects in a single list

print(student1.student_information())
print(student1.student_role())
print("------------------------------")

print(student2.student_information())
print(student2.student_role())
print("------------------------------")

print(student3.student_information())
print(student3.student_role())
print("------------------------------")