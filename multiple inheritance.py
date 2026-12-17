class Father:
    def __init__(self, f_name, f_age):
        self.f_name = f_name
        self.f_age = f_age

    def print_information1(self):
        return "printing father's information....."

    def father_information(self):
        return f"Father's name is : {self.f_name}, age :{self.f_age}"


class Mother:
    def __init__(self, m_name, m_age):
        self.m_name = m_name
        self.m_age = m_age

    def printing_information2(self):
        return "printing mother's information....."

    def mother_information(self):
        return f"Mother's name : {self.m_name}, age : {self.m_age}"




                            # the main thing
                            

class Child(Father, Mother):
    def __init__(self, name, age, f_name, f_age, m_name, m_age):  # the main thing
        self.name = name
        self.age = age

        Father.__init__(self, f_name, f_age)
        Mother.__init__(self, m_name, m_age)

    def child_information(self):
        return f"name of the child : {self.name}, age :{self.age}"


name = input("Enter the name of the child : ")
age = int(input("Enter the age of the child : "))

f_name = input("Enter the name of the father : ")
f_age = int(input("Enter the age of the father : "))

m_name = input("Enter the name of the mother : ")
m_age = int(input("Ente the age of the mother : "))

child1 = Child(name, age, f_name, f_age, m_name, m_age)
print(child1.child_information())
print(child1.print_information1())
print(child1.father_information())
print(child1.printing_information2())
print(child1.mother_information())
