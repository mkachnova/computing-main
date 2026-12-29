while True:
    password = input("Please enter a secure password: ")
    print()

    firstCapital = len(password) > 0 and password[0].isupper()
    lastSymbol = len(password) > 0 and password[-1] in ["#", "$", "%"]

    if firstCapital:
        print("Your password begins with a capital letter. Good!")

    if lastSymbol:
        print("Your password ends with a symbol. Good!")

    if firstCapital and lastSymbol:
        print("This password is secure. Well done.")
        break
    else:
        print("This password is not secure. Try again.")

