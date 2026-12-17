# Grandfather class
class Grandfather:
    def __init__(self, gf_name, gf_age):
        self.gf_name = gf_name
        self.gf_age = gf_age

    def grandfather_information(self):
        return f"Grandfather's name: {self.gf_name}, age: {self.gf_age}"


# Father inherits Grandfather
class Father(Grandfather):
    def __init__(self, gf_name, gf_age, f_name, f_age):

        # Calling Grandfather constructor
        super().__init__(gf_name, gf_age)

        self.f_name = f_name
        self.f_age = f_age

    def father_information(self):
        return f"Father's name: {self.f_name}, age: {self.f_age}"


# Child inherits Father
class Child(Father):
    def __init__(self, gf_name, gf_age, f_name, f_age, name, age):

        # Calling Father constructor
        super().__init__(gf_name, gf_age, f_name, f_age)

        self.name = name
        self.age = age

    def child_information(self):
        return f"Child's name: {self.name}, age: {self.age}"


# Taking user input
gf_name = input("Enter grandfather's name: ")
gf_age = int(input("Enter grandfather's age: "))

f_name = input("Enter father's name: ")
f_age = int(input("Enter father's age: "))

name = input("Enter child's name: ")
age = int(input("Enter child's age: "))


# Creating object
child1 = Child(gf_name, gf_age, f_name, f_age, name, age)

# Calling methods
print(child1.grandfather_information())
print(child1.father_information())
print(child1.child_information())
