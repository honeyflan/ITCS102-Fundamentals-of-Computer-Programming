
#======INTERACTIVE MENU PROGRAM=======
#   game style inspo
import time

#===============ANIMATIONS==============================#
def slow_print(text, delay=0.01): #slow_print delays the delivery of printing
    for cha in text:
        print(cha, end=" ")
        time.sleep(delay)
    print()

def travel(message="Traveling"):
    """Little loading animation between screens.""" #loading screen animation
    print(f"\n{message}", end="")
    for _ in range(3):
        time.sleep(0.4)
        print(" .", end="")
    print("\n")

#================MAIN PROGRAM====================#
print("★──────────────────────────────────────★")
time.sleep(0.5)
slow_print("Welcome to PYTHON WORLD!")
time.sleep(0.5)
print("★──────────────────────────────────────★")
time.sleep(0.5)

name = input("Hello, TRAVELER! What is your name ---> ").title()

travel("Preparing your adventure")
print("Welcome, " + name + "! I am your guide for today with this adventure. Please proceed...")

#================MAIN MAP=========================#
def main_menu():
    print("\t====================================================")
    print("\t|                  PYTHON MAIN MAP                 |")
    print("\t| Please select on where you want to go:           |")
    print("\t====================================================")
    print("\t| A. Print Exercise Plaza                          |") #print statements
    print("\t| B. Variable Village                              |") #variables
    print("\t| C. Operator Outpost                              |") #operators
    print("\t| D. Conditional Crossroads                        |") #Condtional statements
    print("\t| E. Loop Labyrinth                                |") #Loop
    print("\t| F. List Library                                  |") #Listing
    print("\t| G. Function Fortress                             |") #use of functions
    print("\t| H. Leave the Quest                               |") #exit
    print("\t====================================================")

#================PYTHON MAIN MAP CONTENT======================#

#================PRINT STATEMENTS=============================#
#ACT 1
def activity_1():
    print("Name 10x")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print("Honeylet T. Flancia ")
    print()
    print("Course 10x")
    print("Bachelor's of Science in Information Technology")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
    print("Bachelor's of Science in Information Technology ")
#ACT 2
def activity_2():
    print("Hello World !")
#ACT 4
def activity_4():
    #escape sequence
    # \n - new line
    # \t - tab
    # \r - carriage return/ deprecated/obsolete
    # \b - backspace
    # \\ - insert slash
    # \" - insert double quotation

    phrase1 = "\"you can fall in love in an instant, \\its letting go that takes time ,, neleto \nYou go kick the can, \nbut you keep on running"
    phrase2= "Too reach the moon, \nyou have to keep \bon dreaming"

    print(phrase1, phrase2)
# Code Challenge 1
def codech_1():

    phrase1= "\t\t\t\t\t\t\t\t*\n\t\t\t\t\t\t\t*\t\t*\n\t\t\t\t\t\t*\t\t\t\t*\n\t\t\t\t\t*\t\t\t\t\t\t*\n\t\t\t\t\t\t\t\t\t\t\r\t\t\t\t    *\t    *  Hi, My Name is Honeylet T. Flancia   *       *\n\t\t\t\t    *\t    *\t    \t From BSIT-2C  \t\t    *       *\n\t\t\t\t    *\t    *\t    \t\t\t\t    *       *\n\t\t\t\t    *\t    *    *    *    *     *    *    *    *   *\t    *\n\t\t\t\t    *\t    *    *    *    *     *    *    *    *   *\t    *"

    print(phrase1)

#==================VARIABLES SECTION==================================#
#ACT 3
def activity_3():
    #Using Variables

    #int
    age =25
    class_size = 54
    elevations = 1
    Time= 10

    #float
    temp =40.0
    speed = 60.9
    weight = 154
    gpa = 4.0

    #string
    username = "Neletobits"
    Password = "bubuka1106"
    Date = "2026-08-24"

    #Boolean
    is_sun = False

    print("My username", username)
    print("My age", age)
    print("My class_size", class_size)
    print("My elevations", elevations)
    print("My Time", Time)
    print("My temp", temp)
    print("My weight", weight)
    print("My gpa", gpa)
    print("My Password", Password)
    print("My Date", Date)
    print("is is Sunny?", is_sun)
#ACT 6
def activity_6():
    #dynamic , static
    #dynamic - ever changing
    #static - fixed

    name = input("What is your name ? --> ") #by default input would release a string type data
    print("Hello", name)
#ACT 8
def activity_8():
    hobbies =" " #empty string
    
    h = input("What are your hobbies ---> ")
    hobbies += h+ ","
    
    h = input("What else ---> ")
    hobbies += h+ ","
    
    h = input("What else ---> ")
    hobbies += h+ ","
    
    h = input("What else ---> ")
    hobbies += h+ ","
    
    print("My hobbies are {",hobbies, "}")
#=================OPERATORS=======================================#
#ACT 5
def activity_5():
    #Operators Activity
    a = 50
    b = 20
    sum = a + b
    Difference = a - b
    Multiplication = a * b
    Division = a/b


    print("The sum of ",a," and", b," is",sum)
    print("The Difference of ",a," and", b," is" ,Difference)
    print("The product of ",a," and", b," is",a*b)
#ACT 7
def activity_7():
    total = 5

    n = eval(input("enter an number --> "))
    total = total - n

    a = eval(input("enter an number --> "))
    total = total + a

    x = eval(input("enter an number --> "))
    total = total * x

    d = eval(input("enter an number --> "))
    total = total / d

    c = eval(input("enter an number --> "))
    total = total // c

    e = eval(input("enter an number --> "))
    total *= e

    n = eval(input("enter an number --> "))
    total = total + n
    print("Current Total is --", total)
#ACT 9
def activity_9():
    #Relational operator activity

    x = 10
    y = 5

    password1 = "brook"
    password2 = "brook"

    #1
    print( x > y )
    #2
    print( x < y )
    #3
    print(x >= y)
    #4
    print(x <= y)
    #5
    print( x != y)
    #6
    print( x == y)
    print(password1 == password2)
    #7 !=
    print(password1 != password2)
#Code challenge 2
def codech_2():
    #Breakdown fix money value to peso
    # 100, 500, 200, 100, 50, 10, 5,1

    money= eval(input("Enter the money to deposit --->"))
    # in(), Eval(), type()
    #print(type(money))

    print("================================PH BANK BREAKDOWN================================")
    print(" MONEY TO DEPOSIT ------>", money, "php")

    a=19863
    T=0
    fiveH=0
    twoH=0
    H=0
    F=0
    ty=0
    ten=0
    one=0

    print("My current money is", a)
    T=a//1000
    a=a%1000
    print("thousand:", T)
    fiveH=a//500
    a=a%500
    print("Fivehundred:", fiveH)
    twoH=a//200
    a=a%200
    print("twohundred:", twoH)
    H=a//100
    a=a%100
    print("Hundred:", H)
    F=a//50
    a=a%50
    print("Fifthy:", F)
    ty=a//20
    a=a%20
    print("Twenty:", ty)
    ten=a//10
    a=a%10
    print("tenth:", ten)
    one=a//1
    a=a%1
    print("ones:", one)
    print("ones:", one)
#===================CONDITIONAL STATEMENTS=========================#
#ACT 10
def activity_10():
    #Basic if else program

    username = "Neleto"
    password = "Butchi22"

    u = input("Input USERNAME ---> ")
    p = input("Input PASSWORD ---> ")

    if u == username:
        print("username correct")
    else:
        print("incorrect username")

    if p == password:
        print("password correct")
    else:
        print("incorrect password")

    if u == username and p == password:
        print("Login successful")
    else:
        print("Login unsuccessfully")
#ACT 11
def activity_11():
    #import Neleto
     #folder

    username= "Neleto"
    password= "Butchi22"

    u= input("Input USERNAME ---> ")
    p= input("Input PASSWORD ---> ")

    if u == username:
        print("username correct")

    else:
        print("incorrect username")

    if u == password:
        print("password correct")

    else:
        print("incorrect password")

    if not u == username and p == password:
        print("username or password")

    else:
        print("Invalid")
#ACT 12
def activity_12():
    #multiple if and elif conditions

    #Create a python program that would capture age group

    name = input("Please input your name ---> ")

    age= int(input("Please input your age ---> "))


    if age >=0 and age >= 5 :
        print("That age is considered as INFANT ")

    elif age >0 and age <=5 :
        print("That age is considered an INFANT ")
    else:
        print("age invalid")
#ACT 13
def activity_13():
    #The Bank Loan & Interest Rate Approver

    #inputs
    #age
    #is_employed
    #credit_score
    #annual_income
    #has_collateral
    print("Welcome to the Bank Loan ")
    print("_________________________________")
    age= int(input("Enter your age --->  "))
    is_employed= bool(input("Are you employed? --->"))
    credit_score= eval(input("What's your credit score history? --->"))
    annual_income= eval(input("How much is your annual income? --->"))
    has_collateral= bool(input("Do you have any collateral? --->"))
    print("_________________________________")

    base_rate= 0.0
    #Tier 1(High credit)
    if age >= 21 and is_employed == True:
        print("You are now eligible to loan")
        if credit_score >=750:
            base_rate= 4.5
        if annual_income >=100000:
            base_rate=4.5
            print("Your interest rate is", base_rate)
        else:
            base_rate= 5.0
            print("Your interest rate is", base_rate)
    #tier 2 (Fair credit)
    elif credit_score >= 600 and credit_score < 750:
        if has_collateral == "True":
            base_rate= 7.0
            print("Your interest rate is", base_rate)
        elif annual_income < 40000:
            base_rate= 9.5
            print("Your interest rate is", base_rate)
        else:
            base_rate= 8.0
            print("Your interest rate is", base_rate)
    #tier 3 (Low credit)
        if credit_score < 600:
            print("You are not eligible to loan")

    else:
        print("Rejected, you are not eligible to loan")
#Code challenge 3
def codech_3():
    # Inputs:
    sender_name = input("Enter your Name: ")
    type_of_item = input("Enter the type of item you want to ship: ")

    #Boolean inputs for express, international, and fragile:
    is_fragile = input("Is the item fragile? (True/False): ") == "True"
    weight = float(input("Enter the weight in kg: "))
    distance = float(input("Enter the distance in km: "))
    is_express = input("Do you want express shipping? (True/False): ") == "True"
    is_international = input("Is this an international shipment? (True/False): ") == "True"

    # Calculating the Base Cost
    base_cost = (weight * 2.50) + (distance * 0.15)

    #Evaluating the total cost based on the conditions provided:
    if weight <= 2.0 and distance <= 100 and not is_express and not is_international:
        total = 0.00
    elif is_international and is_express:
        total = (base_cost * 1.40) + 50
    elif is_express or (is_international and weight > 20):
        total = (base_cost * 1.20) + 25
    elif weight > 30 or distance > 1000:
        total = base_cost + 30
    else:
        total = base_cost

    total = round(total, 2)

    print("\t________________________________________________________________________________________________\n")
    print("\t\t\t\t\tGlobal Freight Calculator")
    print("\t________________________________________________________________________________________________\n")
    print("\tSender Name: ", sender_name)
    print("\tType of Item: ", type_of_item)
    print("\tWeight (kg): ", weight)
    print("\tDistance (km): ", distance)
    print("\tTotal Cost: $", total)
    print("\t________________________________________________________________________________________________\n")
#Code challenge 4
def codech_4():
    #The Bank Loan & Interest Rate Approver

    #inputs
    #age
    #is_employed
    #credit_score
    #annual_income
    #has_collateral

    #Login
    print("\t____________________________________________________________")
    print("\tWELCOME TO BANK LOAN! PLEASE ENTER YOUR PROFILE INFORMATION")
    correct_username ="Neleto067"
    correct_password ="butchi22"
    print("\t____________________________________________________________")
    #Asking for user login details
    username= input("Please enter your username --->:")
    password= input("Please enter your password --->:")

    #username description
    if username ==  correct_username and password == correct_password:
        print("\nYour username and password is correct! you may proceed")
        #Inputs
        Full_name= input("Please enter your Full name--->")
        age= int(input("Enter your age --->"))
        #comparison
        is_employed = input("Are you employed? (True/False):")
        #description
        Job_description=input("Enter your job description:")
        credit_score= int(input("What is your credit_score history?"))
        annual_income= eval(input("How much is your annual income? --->"))

        base_rate= 0.0

        #Tier 1 (High credit)
        if age >= 21 and (is_employed == "True" or is_employed == "true"):
            print("You are eligible to loan")
            if credit_score >= 750:
                if annual_income >= 100000:
                     base_rate= 4.5
                else:
                    base_rate= 5.0
                    print("Your interest_rate is", base_rate)
        # Tier 2 (Fair credit)
        elif credit_score >= 600 and credit_score < 750:
            collateral_desc = input("Enter the description of collateral---> (e.g, motorcycle, land, house):")
            collateral_value = int(input("Enter the collateral value --->"))
            has_collateral = collateral_value >= 30000

            if not has_collateral:
                print("NOTICE: The collateral you entered did not satisfy the specifications. (Under 30000 value is invalid)")

            if has_collateral == True:
                base_rate = 7.0
                print("Your interest rate is", base_rate)
            elif annual_income < 40000:
                base_rate = 9.5
                print("Your interest rate is", base_rate)
        else:
             base_rate = 8.0
             print("Your interest rate is", base_rate)
    else:
        print("Your access has been denied! Please enter the correct information.")
#=====================LOOPING===========================================#
#ACT 14
def activity_14():
    #Loop

    coders= ['Alan turing', 'Ada love lace', 'Dennies Ritchie']

    for coders in coders:
        print(coders, "Well done!")
    print("Contributed alot")

    #Loop in range

    for bilang in range(1, 5, 2):
        print(bilang)
#ACT 15
def activity_15():
    #looping in nested

    for _ in range(1,10,1):
        for _ in range(9):
            print("x", end= " ")
        print( )

    for _ in range(15):
        for _ in range(5):
            print("^", end= " ")
        print()
#ACT 16
def activity_16():
    #asteries looping

    for x in range(10, 2, -1):
        for y in range(1, x + 1):
            print("*",end=" ")
        print()
#ACT 18
def activity_18():
    #Boolean while looping

    while True:

        question= input(" Do you want to continue? (yes/no)")

        if question == "yes" or question == "Yes":
            print("Yes success")
        else:
            print(" Ok im sad :( ")
            break
#ACT 19
def activity_19():
    #login
    user = "neleto"
    pasw = "4455"
    attempts = 0

    while attempts < 3:
        u = input("Username: ")
        p = input("Password: ")

        if u == user and p == pasw:
            print("Login Successful!")
            print("Attempts made:", attempts)
            return

        attempts = attempts + 1
        print("Wrong username or password.")

    print("Too many attempts. Locked out.")

# Code Challenge 5
def Codech_5():
    for x in range(5, 1, -1):
        for y in range(1, x + 1):
            print("*",end=" ")
        print()

    print("============")

    for x in range(1, 6):
        for y in range(1, x + 1):
            print(y, end=" ")
        print()
# Code Challenge 6
def codech_6():
    size = int(input("Please input the size of x _______?"))

    for x in range(size):
        for y in range(size):
            if x + y == size -1 or x == y:
                print("*", end=" ")
            else:
                print(" ", end= " ")
        print()
# Code Challenge 7
def codech_7():
    # range in num

    num= 2

    for x in range(5):
        for y in range(x + 1):
            print(num, end= " ")
            num = num + 1
        print()
# Code Challenge 8 
def codech_8():
    #Diamond pattern loop
    rows = int(input("Please enter the rows ---> "))

    # Top half (including middle)
    for i in range(rows):
        print(" " * (rows - i - 1) + "*" * (2 * i + 1))

    # Bottom half
    for i in range(rows - 1):
        print(" " * (i + 1) + "*" * (2 * (rows - i - 1) - 1))
# Code Challenge 9
def codech_9():
    # TASK1
    loanamount = 1000
    loanyears = 2
    rate = 0.00256
    remainingloan = loanamount
    principal = loanamount / (loanyears * 12)
    interest = remainingloan * rate
    monthlypayment = interest + principal


    print(f"TASK #1 \n \n Enter the loan amount: ${loanamount} \n Enter the loan period in years: {loanyears}")
    print("\n Payment Schedule \n Month \t | \t Monthly Payment \t | \t Interest \t | \t Principal \t | \t Remaining Loan")
    print("----------------------------------------------------------------------------------------------------------------")

    for x in range(1, (12 * loanyears) + 1):
        interest = remainingloan * rate
        monthlypayment = interest + principal
        remainingloan = remainingloan - principal


        for y in range(0, 1):
            print(f"{x} \t | \t ${monthlypayment:.2f} \t\t | \t ${interest:.2f} \t\t | \t ${principal:.2f} \t | \t ${remainingloan:.2f}")
        print(end="")

    # TASK2
    print("\n\n TASK #2 \n\n")

    for x in range(0, 7):
        for y in range(0, 13):
            if x == 6 or x+y == 6 or x == y - 6:
                print("*", end="")
            else:
                print(" ", end="")
        print()

    # TASK3
    print("\n\n TASK #3 \n\n")

    for x in range(0, 5):
        for y in range(0, 5):
            if x == 0 or x == 4 or x+y == 4:
                print("*", end="")
            else:
                print(" ", end="")
        print()
#============================LISTING======================#
#ACT 17
def activity_17():
    #listing
    cons1= "Venn"
    cons2= "Gab"
    cons3= "Chrys"
    cons4= "cleo"

    cons = ["Venn", "Gab","Chrys","cleo"]

    for c in cons:
        print("Hello", c)

    table= ["wood", "glass", "plastic"]
    print(table[0])
    print(table,[])
#ACT 20
def activity_20():
    my_list = []

    # START
    start = input("Do you know any anime? (YES/NO) --> ").lower()

    # TITLE LOOP
    while start == "yes":
        name = input("What is the title of the anime --> ")
        my_list.append(name)

        # ADD
        start = input("Do you want to continue to give anime title? (YES/NO) --> ").lower()

    # PRINT
    print(my_list)
#ACT 21
def activity_21():
    #jeepney simulator
    passengers=['chrys','dan', 'gab']
    passengers.append("chrys")
    passengers.insert(0, "chrys")
    passengers.remove("gab")

    x= passengers.pop()
    y=passengers.pop(0)

    len(passengers)
    passengers.reverse()



    #prt 1 ( List method is a jeepney method)
    #The jeepney simulator (Interactive)

    route =["Terminal", "Perez park", "Pacific mall"]
    passengers=[]
    SEATS= 6
    FARE= 13
    total= 0

    while True:
        print()
        print("Sakay:", passengers)
        print(len(passengers), "of", SEATS, "seats")
        print("1 sakay 2 priority seat 3 Para po!")
        print("4 Baba sa pinto 5 Baba sa harap")
        print("6 Seat check 7 Balikan 8 Exit")
        choice= input("choice: ")

        if choice == "1":
            if len(passengers) == SEATS:
                print("puno na!!!")
            else:
                name= input("Name ---> ")
                passengers.append(name)
                total= total + FARE
                print(name, "Boarded at the back")

        elif choice == "2":
            if len(passengers) == SEATS:
                print("Puno na!!!")
            else:
                name = input("Name---> ")
                passengers.insert(0, name)
                total = total + FARE
                print(name, "Took the priority seat,")

        elif choice == "3":
            name = input("Who is getting off? ")
            if name in passengers:
                passengers.remove(name)
                print(name, "Got off. Ingat!")
            else:
                print(name, "is not on this jeep. ")

        elif choice == "4":
            if len(passengers) == 0:
                print("The jeep is empty.")
            else:
                left = passengers.pop()
                print(left, "Got off at the door.")

        elif choice == "5":
            if len(passengers) == 0:
                print("The jeep is empty.")
            else:
                front = passengers.pop(0)
                print(front, "Got off at the front.")

        elif choice == "6":
            for i in range(len(passengers)):
                print("Seat", i+1, passengers[i])

        elif choice == "7":
            route.reverse()
            print("Routte:", route)

        elif choice == "8":
            print("Total fare today:", total)
            break
        else:
            print("Invalid choice.")
#ACT 22
def activity_22():
    #Multidimensional List/Dictionary

    #ATTACK ON TITAN(Scout regiment) character description and skills

    eren= ["Squad member of scout_regiment", "Founding Titan", "Full form Titan"]
    mikasa= ["Officer of scout_regiment", "Agility", "Strength"]
    armin= ["Commander of scout_regiment", "Colossal Titan form"]
    levi= ["Squad Captain of scout_regiment", "Omni-directional mobility gear","Intelligence","strength"]
    hange= ["Commander of scout_regiment", "Omni-directional mobility gear","Intelligence"]
    erwin= ["Commander of scout_regiment", "Leadership"]
    sasha= ["Squad member of scout_regiment", "Potato master"]
    jean=["Commanding officer", "Horse"]

    #Fire_force character description and skills
    shinra= ["4th gen","Pyrokinesis","God form"]
    Benimaru= ["Special Fire Force","Asakusa's King of Destruction"]
    Kusakabe= ["the Commander of the Knights of the Ashen Flame","Adola burst"]

    #Soul eater character description and skills
    evansr= ["Scythe meister","Soul Scythe"]
    Blackstar= ["Shadow weapon meister","Art of assassination"]
    Makar= ["Weapon meister","Soul perception"]

    #Haikyuu character description  and skills

    Tobio = ["Karasuno","Setter",]
    Hinata= ["Karasuno","Spiker"]
    Tsukishima= ["Karasuno","Blocker"]

     #Lev 3/ anime dictionary of characters
    Aot={"Eren": eren, "Mikasa": mikasa, "Armin": armin, "Levi": levi, "Hange": hange, "Erwin": erwin, "Sasha": sasha, "Jean": jean}

    print("ATTACK ON TITAN - Scout Regiment")
    for character in Aot:
        print(character, "-", Aot[character])
#======================FUNCTIONS============================#
#ACT 23
def activity_23():
    # Main part of the program
    num_input = int(input("Enter a factorial number: "))
    final_fact = get_factorial(num_input)
    print("Factorial Number:", final_fact)

    my_name = input("Enter your name: ")
    say_hello(my_name)

    box_size = int(input("Input your size of box: "))
    draw_box(box_size)

def get_factorial(number):
    factorial = 1
    for value in range(1, number + 1):
        factorial *= value
    return factorial

def say_hello(name):
    print("Hello,", name)

def draw_box(size):
    for _ in range(size):
        print("*" * size)
#ACT 24
def activity_24():
    while True:
        print("=== MENU ===")
        print("1. Factorial")
        print("2. Greet Me")
        print("3. Draw Box")
        print("4. Exit")

        choice = input("Pick an option: ")

        if choice == "1":
            num = int(input("Enter a number: "))
            ans = get_factorial(num)
            print("The factorial is:", ans)

        elif choice == "2":
            name = input("What is your name? ")
            say_hello(name)

        elif choice == "3":
            size = int(input("Enter size for the box: "))
            draw_box(size)

        elif choice == "4":
            break

        else:
            print("Wrong choice. Try again.")
#==================PLACES OF EACH SUB MENUS=========#
#Print statements
def print_exercise_plaza():
    print("\nLoading...")
    time.sleep(2)
    while True:
        print("\n\nHi, TRAVELER " + name + "! Welcome to Print Exercise Plaza ")
        print("\n\t (What is print in python?) The print() function is your main way to show output.")

        print("\n\t================================================")
        print("\t|             PRINT EXERCISES PLAZA MENU         |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice=input("Enter from the choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌─────────────────────────────────────────┐")
                print("\t│      PRINT EXERCISE CHARACTERISTICS       │")
                print("\t└───────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")
            
                char_choice = input("\nEnter from the choices... ").lower()
                time.sleep(0.2)

                if char_choice == "a":
                    print("\n\tDEFINITION-->")
                    print("\t-print() is a built-in function that displays text, numbers or")
                    print("\t-variable values on the screen.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\t-To show messages, results and values to the user.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tThat is not in the choice, please choose again..")
                
             
        elif sub_choice == "2":
            while True:
                print("\n\t┌────────────────────────────────────────────────┐")
                print("\t│           PRINT EXERCISE ACTIVITIES              │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 1 - Name and Course Intro            │")
                print("\t│ b. Activity 2 - Hello World                      │")
                print("\t│ c. Activity 4 - Escape Sequences                 │")
                print("\t│ d. Code Challenge 1                              │")
                print("\t│ e. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter from the choices: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_1()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_2()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    print("\n\tOUTPUT:")
                    activity_4()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "d":
                    print("\n\tOUTPUT:")
                    codech_1()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "e":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break
        else:
           print("\n\tThat is not in the choice, please choose again..")

#Variable
def variable_village():
    print("\nLoading...")
    time.sleep(2)
    while True:
        print("\n\nHi, TRAVELER " + name + "! Welcome to Variable village. ")
        print("\n\t (What is a variable in python?), A variable is a name that holds a value.")

        print("\n\t=================================================")
        print("\t|              VARIABLES MENU                    |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice=input("Enter from the choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌───────────────────────────────────────────┐")
                print("\t│         VARIABLES CHARACTERISTICS         │")
                print("\t└───────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")

                char_choice = input("\nEnter from the choices: ").lower()

                if char_choice == "a":
                    print("\n\tDEFINITION--->")
                    print("\t-A variable is a named container that stores a value such as")
                    print("\t-A number, text or True/False.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\tTo store data so it can be used and changed later.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tThat is not in the choice, please choose again..")

        elif sub_choice == "2":
            while True:
                print("\n\t┌──────────────────────────────────────────────────┐")
                print("\t│               VARIABLES ACTIVITIES               │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 3 - Variables and Data Types         │")
                print("\t│ b. Activity 6 - User Input                       │")
                print("\t│ c. Activity 8 - Hobby List Builder               │")
                print("\t│ d. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter from the choices: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_3()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_6()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    print("\n\tOUTPUT:")
                    activity_8()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "d":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break

        else:
            print("\n\tThat is not in the choice, please choose again..")

#Operators

def Operator_Outpost():
    print("\nPlease Wait....")
    time.sleep(1)

    while True:
        print("\n\nHi, TRAVELER " + name + "! Welcome to Operators.")
        print("\n\t(What is Operators in python?) Operators are the symbols that work on values.")

        print("\n\t==================================================")
        print("\t|               OPERATOR OUTPOST MENU            |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice = input("\nEnter from the choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌───────────────────────────────────────────┐")
                print("\t│      OPERATORS OUTPOST CHARACTERISTICS      │")
                print("\t└─────────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")

                char_choice = input("\nEnter from the choices: ").lower()

                if char_choice == "a":
                    print("\n\tDEFINITION--->")
                    print("\t-Operators are symbols that perform actions on values, like")
                    print("\t-adding, comparing or combining conditions.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\t-To do math, compare values and join conditions.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tThat is not in the choice, please choose again..")

        elif sub_choice == "2":
            while True:
                print("\n\t┌──────────────────────────────────────────────────┐")
                print("\t│               OPERATORS ACTIVITIES               │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 5 - Arithmetic Operators             │")
                print("\t│ b. Activity 7 - Running Total Calculator         │")
                print("\t│ c. Activity 9 - Relational Operators             │")
                print("\t│ d. Code Challenge 2 - Money Breakdown            │")
                print("\t│ e. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter your choice: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_5()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_7()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    print("\n\tOUTPUT:")
                    activity_9()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "d":
                    print("\n\tOUTPUT:")
                    codech_2()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "e":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break
        else:
            print("\n\tThat is not in the choice, please choose again..")

#Conditional Statements
def conditional_crossroads():
    print("\nLoading....")
    time.sleep(2)

    while True:
        print("\n\nHi, TRAVELER " + name + "! Welcome to Conditional Crossroads.")
        print("\n\tConditionals let your program make decisions.")

        print("\n\t==================================================")
        print("\t|         CONDITIONAL CROSSROADS MENU            |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice = input("\nEnter from the choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌───────────────────────────────────────────┐")
                print("\t│        CONDITIONALS CHARACTERISTICS       │")
                print("\t└───────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")

                char_choice = input("\nEnter from the choices: ").lower()

                if char_choice == "a":
                    print("\n\tDEFINITION--->")
                    print("\t-if, elif and else run a block of code only when a condition")
                    print("\tis True.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\t-To let the program choose what to do.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "2":
            while True:
                print("\n\t┌──────────────────────────────────────────────────┐")
                print("\t│             CONDITIONALS ACTIVITIES              │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 10 - Basic Login Check               │")
                print("\t│ b. Activity 11 - Hidden Password Login           │")
                print("\t│ c. Activity 12 - Age Group Classifier            │")
                print("\t│ d. Activity 13 - Bank Loan Approver              │")
                print("\t│ e. Code Challenge 3 - Freight Calculator         │")
                print("\t│ f. Code Challenge 4 - Bank Loan with Login       │")
                print("\t│ g. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter from the choices: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_10()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_11()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    print("\n\tOUTPUT:")
                    activity_12()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "d":
                    print("\n\tOUTPUT:")
                    activity_13()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "e":
                    print("\n\tOUTPUT:")
                    codech_3()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "f":
                    print("\n\tOUTPUT:")
                    codech_4()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "g":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break
        else:
            print("\n\tThat is not in the choice, please choose again..")
#Looping
def Loop_Labyrinth():
    print("\nLoading....")
    time.sleep(2)

    while True:
        print("\n\nHi, TRAVELER " + name + "! Welcome to Loop Labyrinth.")
        print("\n\t(What is a loop in python?) A loop repeats code so you do not write it again and again.")

        print("\n\t==================================================")
        print("\t|               LOOP LABYRINTH MENU               |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice = input("\nEnter from the choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌───────────────────────────────────────────┐")
                print("\t│           LOOPS CHARACTERISTICS           │")
                print("\t└───────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")

                char_choice = input("\nEnter from the choices: ").lower()

                if char_choice == "a":
                    print("\n\tDEFINITION--->")
                    print("\t-A loop repeats a block of code. Python has for loops and")
                    print("\twhile loops.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\t-To repeat work and keep a program running until it should stop.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "2":
            while True:
                print("\n\t┌──────────────────────────────────────────────────┐")
                print("\t│              LOOP LABYRINTH ACTIVITIES           │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 14 - Loops: for and range            │")
                print("\t│ b. Activity 15 - Nested Loops: Grids             │")
                print("\t│ c. Activity 16 - Asterisk Triangle Loop          │")
                print("\t│ d. Activity 18 - While Loop with Break           │")
                print("\t│ e. Activity 19 - Login with Attempt Counter      │")
                print("\t│ f. Code Challenge 5 - Star and Number Triangles  │")
                print("\t│ g. Code Challenge 6 - X Pattern                  │")
                print("\t│ h. Code Challenge 7 - Counting Number Triangle   │")
                print("\t│ i. Code Challenge 8 - Diamond Pattern            │")
                print("\t│ j. Code Challenge 9 - Loan Schedule and Shapes   │")
                print("\t│ k. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter from the choices: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_14()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_15()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    print("\n\tOUTPUT:")
                    activity_16()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "d":
                    print("\n\tOUTPUT:")
                    activity_18()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "e":
                    print("\n\tOUTPUT:")
                    activity_19()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "f":
                    print("\n\tOUTPUT:")
                    Codech_5()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "g":
                    print("\n\tOUTPUT:")
                    codech_6()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "h":
                    print("\n\tOUTPUT:")
                    codech_7()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "i":
                    print("\n\tOUTPUT:")
                    codech_8()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "j":
                    print("\n\tOUTPUT:")
                    codech_9()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "k":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break
        else:
            print("\n\tThat is not in the choice, please choose again..")

#LISTING
def List_library():
    print("\nLoading....")
    time.sleep(2)

    while True:
        print("\n\nHi, TRAVELER " + name + "! Welcome to List Library.")
        print("\n\tA list keeps many items in one variable.")

        print("\n\t==================================================")
        print("\t|               LIST LIBRARY MENU                 |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice = input("\nEnter from the choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌───────────────────────────────────────────┐")
                print("\t│           LISTS CHARACTERISTICS           │")
                print("\t└───────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")

                char_choice = input("\nEnter from the choices: ").lower()

                if char_choice == "a":
                    print("\n\tDEFINITION--->")
                    print("\t-A list stores many values, in order, inside square brackets.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\t-To keep related items together and add, remove or change them.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "2":
            while True:
                print("\n\t┌──────────────────────────────────────────────────┐")
                print("\t│                 LISTS ACTIVITIES                 │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 17 - Lists and Indexing              │")
                print("\t│ b. Activity 20 - Anime Title Collector           │")
                print("\t│ c. Activity 21 - Jeepney Simulator               │")
                print("\t│ d. Activity 22 - Anime Characters                │")
                print("\t│ e. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter from the choices: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_17()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_20()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    print("\n\tOUTPUT:")
                    activity_21()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "d":
                    print("\n\tOUTPUT:")
                    activity_22()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "e":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break
        else:
         print("\n\tThat is not in the choice, please choose again..")

#FUNCTIONS
def Function_Fortress():
    print("\nLoading....")
    time.sleep(2)

    while True:
        print("\n\nHi,TRAVELER " + name + "! Welcome to Function Fortress.")
        print("\n\t(What is a Function in python?) A function is a named block of code you can run many times.")

        print("\n\t==================================================")
        print("\t|             FUNCTION FORTRESS MENU              |")
        print("\t==================================================")
        print("\t| 1. Characteristics                             |")
        print("\t| 2. Activities                                  |")
        print("\t| 3. Back to Main Menu                           |")
        print("\t==================================================")

        sub_choice = input("\nEnter from your choices: ")

        if sub_choice == "1":
            while True:
                print("\n\t┌───────────────────────────────────────────┐")
                print("\t│         FUNCTIONS CHARACTERISTICS         │")
                print("\t└───────────────────────────────────────────┘")
                print("\t┌───────────────────────────────────────────┐")
                print("\t│ a. Definition                             │")
                print("\t│ b. Purpose                                │")
                print("\t│ c. Return to Sub Menu                     │")
                print("\t└───────────────────────────────────────────┘")

                char_choice = input("\nEnter from your choices: ").lower()

                if char_choice == "a":
                    print("\n\tDEFINITION--->")
                    print("\t-A function is a block of code with a name, made with def, that")
                    print("\truns when you call it.")
                elif char_choice == "b":
                    print("\n\tPURPOSE--->")
                    print("\t-To reuse code and keep a program organized.")
                elif char_choice == "c":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "2":
            while True:
                print("\n\t┌──────────────────────────────────────────────────┐")
                print("\t│           FUNCTION FORTRESS ACTIVITIES          │")
                print("\t└──────────────────────────────────────────────────┘")
                print("\t┌──────────────────────────────────────────────────┐")
                print("\t│ a. Activity 23 - Factorial, Greeting, Box        │")
                print("\t│ b. Activity 24 - Menu Using Functions            │")
                print("\t│ c. Return to Sub Menu                            │")
                print("\t└──────────────────────────────────────────────────┘")

                act_choice = input("\nEnter from the choices: ").lower()

                if act_choice == "a":
                    print("\n\tOUTPUT:")
                    activity_23()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "b":
                    print("\n\tOUTPUT:")
                    activity_24()
                    input("\n\tPress Enter to continue...")
                elif act_choice == "c":
                    break
                else:
                    print("\n\tInvalid choice, try again.")

        elif sub_choice == "3":
            break
        else:
         print("\n\tThat is not in the choice, please choose again..")

while True:
    main_menu()
    choice = input("\n\tEnter where you want to Adventure : ").upper()

    if choice == "A":
        print_exercise_plaza()
    elif choice == "B":
        variable_village()
    elif choice == "C":
         Operator_Outpost ()
    elif choice == "D":
        conditional_crossroads()
    elif choice == "E":
        Loop_Labyrinth ()
    elif choice == "F":
        List_library()
    elif choice == "G":
        Function_Fortress()
    elif choice == "H":
        print("\n\tGoodbye, TRAVELER " + name + "! May we see each other on our next adventure !")
        break
    else:
        print("\n\tThat is not in the choice, please choose again..")
