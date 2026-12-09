email_raw = "     jOhN.dOe@ExAmPle.Com"

email_cleaned = email_raw.strip().lower()

at_index = email_cleaned.index("@")

username = email_cleaned[:at_index]

domain = email_cleaned[at_index + 1:]

print(f"email: {email_cleaned}")
print(f"username: {username}")
print(f"domain: {domain}")