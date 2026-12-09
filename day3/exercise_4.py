attemps = 0

password = "secure123"

while attemps < 5:
    user_input = input("Enter your password: ")
    if user_input == password:
        print(f"Access granted on attemp {attemps + 1}.")
        break
    else:
        attemps += 1
        print(f"Incorrect password. You have {5 - attemps} attempts left.")
