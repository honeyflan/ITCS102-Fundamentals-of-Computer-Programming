my_list = []

# Ask the user if they want to start
start = input("Do you know any anime? (YES/NO) --> ").lower()

# Keep asking for titles as long as the user says yes
while start == "yes":
    name = input("What is the title of the anime --> ")
    my_list.append(name)
    
    # Ask if they want to add another one
    start = input("Do you want to continue to give anime title? (YES/NO) --> ").lower()

# When the loop ends (user said no or something else), print the list
print(my_list)
