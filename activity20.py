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
