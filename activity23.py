def get_factorial(num):
    result = 1
    # Multiply from num down to 1
    while num > 0:
        result = result * num
        num = num - 1
    return result

def say_hello(user_name):
    print("hi " + user_name)

def draw_box(side_length):
    # Loop through rows
    for r in range(side_length + 1):
        line = ""
        # Loop through columns
        for c in range(side_length + 1):
            # Check if it's on the border
            if r == 0 or c == 0 or r == side_length or c == side_length:
                line = line + "* "
            else:
                line = line + "  "
        print(line)

# Main part of the program
num_input = int(input("Enter a factorial number: "))
final_fact = get_factorial(num_input)
print("Factorial Number:", final_fact)

my_name = input("Enter your name: ")
say_hello(my_name)

box_size = int(input("Input your size of box: "))
draw_box(box_size)
