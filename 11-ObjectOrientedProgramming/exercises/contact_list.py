# A module with the ContactList class: stores contacts and displays them.

class ContactList:
    def __init__(self):
        self.contacts = []  # list of Contact objects

    def add_contact(self, contact):
        self.contacts.append(contact)

    def display_contacts(self):
        print("CONTACT LIST")
        for contact in self.contacts:
            print(contact)  # print() calls Contact.__str__()
