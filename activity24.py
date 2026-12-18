from activity23 import factorial, greet_me, box
import os

while True:
    print("=== MENU ===")
    print("1. Factorial")
    print("2. Greet Me")
    print("3. Draw Box")
    print("4. Exit")
    
    choice = input("Pick an option: ")

    if choice == "1":
        os.system('cls')
        num = int(input("Enter a number: "))
        ans = factorial(num)
        print("The factorial is:", ans)

    elif choice == "2":
        os.system('cls')
        name = input("What is your name? ")
        greet_me(name)

    elif choice == "3":
        os.system('cls')
        size = int(input("Enter size for the box: "))
        box(size)

    elif choice == "4":
        os.system('cls')
        break

    else:
        print("Wrong choice. Try again.")
