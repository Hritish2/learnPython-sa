import baseModel
class child(baseModel.mother):
    def __init__(self, name, email):
        super().__init__(name)
        self.name = name
        self.email = email

    def show_detail(self):
        return self.name, self.email

name = "child"
print (child(name, "child@example.com").show_detail())