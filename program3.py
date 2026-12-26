#Expert system for Name reverse with Exit option 

print("welcome to the name reverse program")
while True :
    name = input("\nEnter your name : ")

    reversed_name = name[::-1]

    print("reversed name : ",reversed_name)

    choice = input("Do you want to reversed another name ? (yes/no): ")
    if choice.lower() == "no" :
        print("Thank you for using the name reverse program. goodbye!")
        break