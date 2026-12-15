class negative_error(Exception):
    pass

def check_positive(number: int) -> int:
    if number < 0:
        raise negative_error("Negative number is not allowed")
    else:
        print(f"{number} is a positive number")

number = check_positive(-2)
print(number)