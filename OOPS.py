# the opps concept of init method that allows the developer to give the values with assining the object itself.

# class student:
#     def __init__(self, name, age, course):
#         self.course = course
#         self.name = name
#         self.age = age

#     def show_details(self):

#         print(
#             f"name : ",
#            self.name,
#            f"\nage : ",
#           self.age, 
#           f"\ncousrse : ",
#           self.course,"\n\n"
#             )

# student1 = student("bunty jha",22, 'becholers in business administration')
# student2 = student("Rakesh chaudhary", 21, ' becholers in biotechnology')
# student3 = student("aditya kumar jha", 21, "bacholers in AI/ML")

# student1.show_details()
# student2.show_details()
# student3.show_details()

# This is the example of the as required argument and the difault argument.


# class student:
#     def __init__(self, name, age = 18, course= "python full Stack", city = "mumbai"):
#         self.name = name 
#         self.age = age 
#         self.course = course
#         self.city = city

#     def show_details(self):
#         print(
#         f"Name: {self.name}\n"
#         f"Age: {self.age}\n"
#         f"Course: {self.course}\n"
#         f"City: {self.city}\n"
#         )
# s1 = student("Aditya")

# s2 = student("Rahul", 22)

# s3 = student("Aman", 20, "Data Science")

# s4 = student("Rakesh", 21, "AI/ML", "Pune")


# s1.show_details()
# s2.show_details()
# s3.show_details()
# s4.show_details()

# This will make use the class attribute and instance attributes.
# class Employee:
#     Company = "Tech sollution"

#     def __init__(self, name, salary, department):
#         self.name = name
#         self.salary = salary
#         self.deparment = department

#     def show_details(self):
#         print(
#             f"Employee name: {self.name}",
#             f"\nCompany: {self.Company}",
#             f"\nSalary: {self.salary}",
#             f"\nDepartment: {self.deparment}\n\n"
#         )


# E1 = Employee(f"ADITYA JHA", 200000,f"AI-ENGINEER")
# E2 = Employee(f"RAKESH CHAUDHARY", 300000, f"BIOLOGIST")
# E3 = Employee(f"HARIDARSHAN JHA", 300000,f"BUSINESS STRATEGIST")

# Employee.Company = "Tech with Trend"
# E1.Company = "Individual Tech"

# E1.show_details()
# E2.show_details()
# E3.show_details()

#This time we will going to make the code which is going to discribe the instance method, class method and the static method

# class employe:

#     company = "Tech solution"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def show_details(self):
#         print(
#             f"The Employee:- \n name: {self.name} \n company: {self.company} \n salary: {self.salary}\n\n"
#         )     

#     @classmethod
#     def change_company(cls, name):
#         cls.company = name

#     @staticmethod
#     def is_valid_salary(salary):
#         return salary > 0
    
    
# E1 = employe("Aditya", 200000)
# E2 = employe("Rahul", -5000)

# E1.show_details()
# E2.show_details()

# employe.change_company("OpenAI")

# print(f"\n\nThe new name of company: ",employe.company)

# print("Salary of Aditya: ",employe.is_valid_salary(E1.salary))
# print("Salary of Rahul: ",employe.is_valid_salary(E2.salary))

# This code is to understand the public and the private attribute system.


# class BankaAccount:
#     def __init__(self, name, balance):
#         self.account_holder = name
#         self._balance = balance

#     def show_details(self):
#         print(
#             f"The Bank Account details:-\n"
#             f"Account holder: {self.account_holder}"
#             f"\nBalance: {self._balance}\n"
#         )
# account_1 = BankaAccount("Aditya jha", 3000000)
# account_2 = BankaAccount("rakesh chaudhary", 4000000)

# account_1.show_details()
# account_2.show_details()

#  This is the example of getter and setter.

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = 0
#         self.set_salary(salary)

#     def get_salary(self):
#         return self.__salary
    
#     def set_salary(self, amount):
#         if amount > 0:
#             self.__salary = amount
#         else:
#             print("Invalid amount")

# E1 = Employee("Aditya", -50000)

# print(E1.get_salary())

# E1.set_salary(80000)
# print(E1.get_salary())

# E1.set_salary(-5000)
# print(E1.get_salary())

#This code is to access the @property decorator for the encapsulation
 
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = 0
#         self.salary = salary

#     @property
#     def salary(self):
#         return self.__salary

#     @salary.setter
#     def salary(self, amount):
#         if amount > 0:
#             self.__salary = amount
#         else:
#             print(f"Invalid amount")


# employee = Employee(f"Haridarshan jha", 500000)

# print(employee.salary)

# employee.salary = 80000
# print(employee.salary)

# employee.salary = -5000
# print(employee.salary)


# This code is to make the inheritance possible for the vehicle.

# class vehicle:
#     def __init__(self, Brand, model):
#         self.brand = Brand
#         self.model = model

#     def show_details(self):
#         print(f"Brand: {self.brand} | Model: {self.model}")
    

# class car(vehicle):
#     pass
    

# class Bike(vehicle):
#     pass

# V1 = car(f"BMW", f"M4 - competition")
# V2 = Bike(f"BMW", f"G 310 RR")

# V1.show_details()
# V2.show_details()


#This is the example of the method overwriting of the Inheritance.

class Employee:
    def __init__(self, name, salary):
        self.name = name 
        self.__salary = 0
        self.salary = salary

    def show_details(self):
        print(f"Name: {self.name} \nSalary: {self.__salary}")


    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, amount):
        if amount > 0:
            self.__salary = amount
        else:
            print(f"Invalid amount")

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def show_details(self):
        super().show_details()
        print(f"Programming Language: {self.programming_language}\n")

dev = Developer("Aditya", 80000, "Python")
dev.show_details()