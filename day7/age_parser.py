def age_parser():
    try:
        age = int(input("Enter your age: "))
    except ValueError as e:
        print("Invalid input. Please enter a valid integer for age.",e)
        return -1
    finally:
        print("code successful")
    return age

age = age_parser()
print(age)


            
        

