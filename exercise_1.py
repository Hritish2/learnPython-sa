raw_name = input ("Enter your name: ")
raw_birth_year = input ("Enter your year (YYYY): ")

cleaned_name = raw_name.strip().title()

birth_year = int(raw_birth_year.strip())

current_year = 2024

age = current_year - birth_year

person = f"Hello {cleaned_name}, you are {age} years old."
print(person)


