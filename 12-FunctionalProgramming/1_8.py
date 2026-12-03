# A program that returns the initials of a name and a surname, using a lambda function.

# anonymous function: first letter of the name + first letter of the surname
initials = lambda name, surname: name[0] + surname[0]

print(initials("Jakub", "Bone"))
print(initials("Lucy", "Smith"))
