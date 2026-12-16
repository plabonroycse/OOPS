from abc import ABC, abstractmethod

class Student(ABC):
    def __init__(self, name, dept, season):
        self.name = name
        self.dept = dept
        self.season = season

    @abstractmethod
    def level(self, level: int) -> str:
        pass

    @abstractmethod
    def semester(self, semester: int) -> str:
        pass

class Informations(Student):
    def __init__(self, name, dept, season):
        super().__init__(name, dept, season)

    def level(self, level):
        return f"Name: {self.name}, Level: {level}"

    def semester(self, semester):
        return f"Department: {self.dept}, Semester: {semester}"


name = input("Enter the name of the student : ")
dept = input("Enter the department : ")
season = int(input("Enter the season : "))
level = int(input("Enter the level : "))
semester = int(input("Enter the semester : "))
object = Informations(name, dept, season)
print(object.level(level))
print(object.semester(semester))
