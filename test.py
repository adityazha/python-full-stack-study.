#for printing the number 1;22;333;4444
# for row in range(1, 4):
#     for column in range(1, row + 1):
#           print(row, end=" ")
#     print()
#To find a specific number.
# numbers = [10,20,30,35,50,40,50,30]

# for number in numbers:
#     if number == 40:
#         print(number , "found")
#         break
# else:
#         print("not found")

#by using def function find the volume of sphere 
# def sphere_volume(r):
#     pie = 22/7
#     vol = (4 * pie * r**3)/3
#     return vol

# t = int(input("number of times you want to run this code : ", ))

# for _ in range(t):
#     r = int(input("Radius: ", ))
#     print(sphere_volume(r))
# this program is to make a new list which is all even in the old list but before including it into the new list multiply by 3 from numbers 
# numbers = [4, 7, 10, 13, 16, 21]

# new_numbers = []

# for number in numbers:
#     if number % 2 == 0:
#         new_number = number * 3
#         new_numbers.append(new_number)

# print(new_numbers)
# modified form 
# numbers = [4, 7, 10, 13, 16, 21]

# new_numbers = [number * 3 for number in numbers if number % 2==0]

# print(new_numbers) 
# discout price code.

# prices = [499, 1200, 799, 2500, 1500]

# discounted_prices = []

# for price in prices:
#     if price >= 1000:
#         discounted_price = price * 0.90
#         discounted_prices.append(discounted_price)

# print(discounted_prices)
# # with list comprehension
# prices = [499, 1200, 799, 2500, 1500]

# discounted_price = [price * 0.90 for price in prices if price >= 1000]

# print(discounted_price)


# This code is for using local and global variable .
# marks = 100

# def percentage():
#     marks = " outstanding "
#     return marks

# print(percentage)
# print(marks)
# FOOD = "PIZZA"
# FOOD = FOOD.replace("Z","S")
# print(FOOD)

# import pandas as pd

# data = { "Name" : {"asha", "aditya", "akmal", "tahseen", "anand", "rohan"}, "Gender" :{"Female", "Male", "Male", "Male", "Male", "Male"},"Marks" :{"85", "80", "90", "75","50", "56"}}

# df = pd.DataFrame(data)

# print("Dataset")
# print(df)

# print("\nGender,Distribution: ")
# print(df["Gender"].Value.count())

# print("\nAverage Marks: ")
# print(df("marks").mean())


# users = {
#     "user001": {
#         "name": "Aditya kumar jha",
#         "mobile": "9266810613",
#         "email": "adityajhaji279@gmail.com",
#         "password": "Aaditya123"
#     },
#     "user002": {
#         "name": "rajat",
#         "mobile": "9096069720",
#         "email": "rajatjha279@gmail.com",
#         "password": "rajat123"
#     },
#     "user003": {
#         "name": "satyam kumar chaudhary",
#         "mobile": "8624981784",
#         "email": "satyamchaudhary23@gmail.com",
#         "password": "satyamch123"
#     }
# }
# def find_user(login_input):
#     """Return a user ID when the input matches an existing user."""
#     login_input = login_input.strip().lower()

#     for userid, data in users.items():
#         if login_input == userid.lower():
#             return userid
#         if login_input == data["email"].lower():
#             return userid
#         if login_input == data["mobile"]:
#             return userid

#     return None


# def get_next_userid():
#     """Create the next ID: user004, user005, and so on."""
#     user_numbers = [
#         int(userid[4:])
#         for userid in users
#         if userid.startswith("user") and userid[4:].isdigit()
#     ]
#     return f"user{max(user_numbers, default=0) + 1:03d}"


# def register_user():
#     """Collect and add a new user. Returns the new ID, or None on failure."""
#     print("\n===== CREATE NEW USER =====")

#     name = input("Enter name: ").strip()
#     email = input("Enter email: ").strip().lower()
#     mobile = input("Enter mobile number: ").strip()
#     password = input("Create password (at least 8 characters): ")

#     if not name or not email or not mobile or not password:
#         print("All fields are required. Registration cancelled. ❌")
#         return None

#     if len(password) < 8:
#         print("Password must be at least 8 characters. Registration cancelled. ❌")
#         return None

#     if find_user(email) is not None:
#         print("That email is already registered. ❌")
#         return None

#     if find_user(mobile) is not None:
#         print("That mobile number is already registered. ❌")
#         return None

#     new_userid = get_next_userid()
#     users[new_userid] = {
#         "name": name,
#         "email": email,
#         "mobile": mobile,
#         "password": password
#     }

#     print(f"\nUser created successfully! Your user ID is: {new_userid} 🎉")
#     return new_userid


# def show_user_details(userid):
#     user = users[userid]
#     print("===== USER DETAILS =====")
#     print("User ID:", userid)
#     print("Name:", user["name"])
#     print("Mobile:", user["mobile"])
#     print("Email:", user["email"])


# # ---------------- LOGIN ----------------
# def login():
#     print("======== TERMINAL LOGIN SYSTEM ========")

#     login_input = input("Enter user ID, mobile, or email: ")
#     userid = find_user(login_input)

#     if userid is None:
#         print("User not available.")
#         create_user = input("Create a new user? (y/n): ").strip().lower()

#         if create_user in ("y", "yes"):
#             new_userid = register_user()
#             if new_userid is not None:
#                 print("\nRegistration complete. You are now logged in. 🎉")
#                 show_user_details(new_userid)
#         return

#     password = input("Your password: ")

#     if len(password) < 8:
#         print("Password must be at least 8 characters. ❌")
#         return

#     if password != users[userid]["password"]:
#         print("Wrong password. Try again. ❌")
#         return

#     print(f"\nLogin successful! Welcome, {userid} 🎉")
#     show_user_details(userid)


# login()

# marks = {" math": 89, "hindi": 90, "science": 99} 

# marks.update({"english":97})
# for subject, score in marks.items():
#     print(subject,"->",score)

# key = [ "name", "class", "rool no.","sub","marks"]
# values = ["aditya", " 2^nd year", "FSAL25024", "SCIENCE", " 98"]
# details = dict(zip(key, values))

# print(details)


# Global = 10
# def show():
#     Local = 19
#     print("global:", Global,"local: ", Local)
#     Local = 34
#     print("changed local : ",Local)

# def change():
#     global Global
#     Global = 100
#     print("changed global: ",Global)
# show()
# change()
# print(Global)
# print("this is the first time i am writing code this much fast  and it hiting my dopamine")


# num = str(input("Enter some palindrome: "))
# if num == num [::-1]:
#     print("it is a palindrome")
# else:
#     print("sorry it is not a palindrome")

# name = ["aditya zha", "komal jha", "ayush jha", "rakesh chaudhary", "haridarshan jha"]
# marks = [99, 80, 98, 97, 89]

# data = dict(zip(name, marks))

# def Enumerates():
#     for i, name in enumerate(data, start = 1):
#         print(i, name)
#     return Enumerates

# print(data)
# Enumerates()

# dic=dict.fromkeys(["a", "b","aditya", "mosque"], 0)
# for i in dic:
#     print(i,end ="\n")
# print(dic)
# l1 = [2,4,5,3]
# L1 = l1[0]
# for nums in l1:
#     L1 = nums
#     print(L1)
# print("done")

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


class student:
    def __init__(self, name, age = 18, course= "python full Stack", city = "mumbai"):
        self.name = name 
        self.age = age 
        self.course = course
        self.city = city

    def show_details(self):
        print(
        f"Name: {self.name}\n"
        f"Age: {self.age}\n"
        f"Course: {self.course}\n"
        f"City: {self.city}\n"
        )
s1 = student("Aditya")

s2 = student("Rahul", 22)

s3 = student("Aman", 20, "Data Science")

s4 = student("Rakesh", 21, "AI/ML", "Pune")


s1.show_details()
s2.show_details()
s3.show_details()
s4.show_details()