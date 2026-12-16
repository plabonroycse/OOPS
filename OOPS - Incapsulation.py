class Students:
    def __init__(self, name, age, dept):

        # the private variable
        self.__name = name

        # the protected variable
        self._age = age

        # the public variable
        self.dept = dept

    def information(self):
        return f"name of the student : {self.__name}, age of the student : {self._age}, the department : {self.dept}"


name = input("Enter the name of the student : ")
age = int(input("Enter the age of the student : "))
dept = input("Enter the name of the department : ")
object = Students(name, age, dept)
print(object.information())
