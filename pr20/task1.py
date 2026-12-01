class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def describe(self):
        return f"{self.name} {self.surname}"


class Student(Person):
    def __init__(self, name, surname, group):
        super().__init__(name, surname)
        self.group = group

    def describe(self):
        return f"{super().describe()}, {self.group}"


class GroupLeader(Student):
    def __init__(self, name, surname, group, phone):
        super().__init__(name, surname, group)
        self.phone = phone

    def describe(self):
        return (
            f"{super().describe()}, "
            f"group leader, {self.phone}"
        )


print("Teodorovych Oskar, IT-32")

student = Student(
    "Oskar",
    "Teodorovych",
    "IT-32"
)

leader = GroupLeader(
    "Andrii",
    "Kovalenko",
    "IT-32",
    "+380 67 000 00 00"
)

print(student.describe())
print(leader.describe())
