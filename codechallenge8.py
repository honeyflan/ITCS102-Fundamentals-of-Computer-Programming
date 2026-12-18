# CODE CHALLENGE 8 
#Diamond pattern loop
rows = int(input("Please enter the rows ---> "))

# Top half (including middle)
for i in range(rows):
    print(" " * (rows - i - 1) + "*" * (2 * i + 1))

# Bottom half
for i in range(rows - 1):
    print(" " * (i + 1) + "*" * (2 * (rows - i - 1) - 1))
