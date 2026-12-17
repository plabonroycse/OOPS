class Students:
    def __init__(self, name, dept, season):
        self.name = name
        self.dept = dept
        self.season = season

    def information(self):
        return f"Name: {self.name}, Department: {self.dept}, Season: {self.season}"

    def university(self):
        return "University: HSTU"


class Result(Students):
    def __init__(self, name, dept, season, cgpa):
        super().__init__(name, dept, season)
        self.cgpa = cgpa

    def result(self):
        return f"Result: {self.cgpa}"


# Student 1 Information
print("Enter Student 1 Information")

name1 = input("Enter name: ")
dept1 = input("Enter department: ")
season1 = int(input("Enter season: "))
cgpa1 = float(input("Enter CGPA: "))

student1 = Result(name1, dept1, season1, cgpa1)


# Student 2 Information
print("\nEnter Student 2 Information")

name2 = input("Enter name: ")
dept2 = input("Enter department: ")
season2 = int(input("Enter season: "))
cgpa2 = float(input("Enter CGPA: "))

student2 = Result(name2, dept2, season2, cgpa2)


# Display Student 1
print("\nStudent 1 Details")
print(student1.information())
print(student1.university())
print(student1.result())


# Display Student 2
print("\nStudent 2 Details")
print(student2.information())
print(student2.university())
print(student2.result())
