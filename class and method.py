class Students:

    # creating the constructor
    def __init__(self, name, math, physics, chemistry):
        self.name = name
        self.math = math
        self.physics = physics
        self.chemistry = chemistry

    # the method
    def average(self):
        total_average = self.math + self.chemistry + self.chemistry
        return f"student : {self.name} the average is : {total_average}"


# inputs
name = input("Enter the name of the student : ")
math = int(input("Enter the marks of math : "))
physics = int(input("Enter the marks of physics : "))
chemisrty = int(input("Enter the marks of chemistry : "))

# creating the object
object = Students(name, math, physics, chemisrty)
print(object.average())
