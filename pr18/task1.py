class Student:
    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year

    def card(self):
        name = self.full_name()
        return (
            "+---------------------------+\n"
            f"| {name:<25} |\n"
            f"| group: {self.group:<18} |\n"
            f"| age in 2026: {self.age(2026):<13} |\n"
            "+---------------------------+"
        )


# Дані студента
student1 = Student(
    "Oskar",
    "Teodorovych",
    "IT-32",
    2007
)

# Другий студент — приклад
student2 = Student(
    "Andrii",
    "Kovalenko",
    "IT-32",
    2006
)

print("Teodorovych Oskar, IT-32")
print(student1.card())
print()
print(student2.card())
