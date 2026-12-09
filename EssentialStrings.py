raw_input = "  Kathmandu, Nepal  \n"
cleaned = raw_input.strip()
print (cleaned)

uppercase = cleaned.upper()
print (uppercase)

lowercase = cleaned.lower()
print (lowercase)

replaced = cleaned.replace("Kathmandu", "Pokhara")
print (replaced)


final_cleaned = raw_input.strip().replace("Kathmandu", "Pokhara").upper()
print (final_cleaned)