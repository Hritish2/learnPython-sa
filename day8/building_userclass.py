class user:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def checking_email(self):
        if "@" in self.email:
            return {"name": self.name, "email": self.email}
        else:
            return "Invalid email address. Please provide a valid email."

    


