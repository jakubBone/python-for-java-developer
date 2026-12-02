# A module with the Contact class: one contact with a name, an e-mail and a telephone number.

class Contact:
    def __init__(self, name, email, telephone):
        self.name = name
        self.email = email
        self.telephone = telephone

    def __str__(self):
        return f"{self.name:<12} {self.email:<22} {self.telephone}"
