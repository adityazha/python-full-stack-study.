# #AI Expert word counter program

# print("welcome to the AI Expert word counter program")
# sums = [0]
# while True :
#     text = input("\nEnter a sentence: ")

#     words = text.split()
#     count = len(words)
#     sums.append(count)       

#     print("Number of words in the sentence : ", count)

#     choice = input("Do you want to enter another sentence ? (yes/no/count All) : ")

#     if choice.lower() == "no" :
#         print("Thank you for using the AI Expert word counter program. goodbye!")
#         break
#     if choice.lower() == "count all" :
#         total = sum(sums)
#         print(f"the total number of the words in the sentence is: {total}")
#         print(f"total number of the sentence you have given is :{len(sums)}")
        
# float main input lena hai agaar input galat ho to value error or zerodivision error aaye to usko v solve kare aur sucessfull division ka output print kare.
from contextlib import contextmanager

@contextmanager
def division():
    print("let's do division")
    try:
        n = float(input("give me your dividend:"))
        m = float(input("give me the divisor:"))    
        yield n,m
    finally:
        print("Process complete")
try:
    with division() as (n,m):
            divide = n/m
            print(f"Result:{divide}")
except ZeroDivisionError:
        print("it can't be divide by zero")
except ValueError:
    print("you need to give some number.")

print("Done")