# A program that creates employees and prints their short codes (surname, first letter, seniority).

class Employee:
    def __init__(self, name, surname, age, seniority):
        self.name = name
        self.surname = surname
        self.age = age
        self.seniority = seniority  # number of years worked

    def __str__(self):
        code = f"{self.surname}{self.name[0]}{self.seniority}"
        # adults (18+) get uppercase letters, others lowercase
        if self.age >= 18:
            return code.upper()
        return code.lower()

print(Employee("Anna", "May", 17, 7))      # maya7
print(Employee("George", "Brown", 21, 4))  # BROWNG4
