#getpass

import getpass

user = "neleto"
pasw= "4455"
attempts = 0

while True:
    u = input("Username: ")
    # getpass hides the text while typing
    p = getpass.getpass("Password: ")

    if u == user and p == pasw:
        print("Login Successful!")
        print("Attempts made:", attempts)
        break
    else:
        print("Wrong username or password.")
        attempts = attempts + 1
