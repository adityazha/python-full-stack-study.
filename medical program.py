print(" simple medical program ")

print(" \n ====WELCOME TO MADICAL PROGRAM EVALUATION==== ")

while True:
    print("\n please answer the following questions with yes or no  ")

    fever = input(" Do you have a fever ? ").lower()
    cough = input(" Do you have a cough ? ").lower()
    headache = input(" Do you have a headache ? ").lower()

    if fever == "yes" and cough == "yes" and headache == "yes":
        print("\n you may have the flu ")

    elif fever == "yes" and cough =="yes" and headache == "no":
        print("\n you may have a cold ")

    elif fever == "yes" and cough == "no" and headache == "yes":
        print("\n you may have a fever ")

    elif fever == "no" and cough == "yes" and headache == "yes":
        print("\n you may have a respiratory infection ")

    elif fever == "no" and cough == "no" and headache == "yes":
        print("\n you may have a migraine ")

    elif fever == "no" and cough == "yes" and headache == "no":
        print("\n you may have a cough ")

    elif fever =="yes" and cough == "no" and headache == "no":
        print("\n you may have a fever ")
    else:
        print("\n CONGRATS YOU ARE HEALTHY 🎉 ")
    
    continue_program = input("\n Do you want to continue ?(yes/no) ").lower()
    if continue_program != "yes":
        print("\n ====Thank you for using the medical program. stay healthy😉 ====")
        break
