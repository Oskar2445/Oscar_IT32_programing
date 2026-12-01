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

person = Person("Oskar", "Teodorovych")
student = Student("Oskar", "Teodorovych", "IT-32")
leader = GroupLeader(
    "Andrii", "Kovalenko", "IT-32",
    "+380 67 000 00 00"
)

classes = [Person, Student, GroupLeader]
objects = [person, student, leader]

print("\nISINSTANCE results:")
print(f"{'Object':<15}", end="")
for cls in classes:
    print(f"{cls.__name__:<15}", end="")
print()

for obj in objects:
    print(f"{type(obj).__name__:<15}", end="")
    for cls in classes:
        print(f"{str(isinstance(obj, cls)):<15}", end="")
    print()

print("\nISSUBCLASS results:")
print(f"{'Class':<15}", end="")
for cls in classes:
    print(f"{cls.__name__:<15}", end="")
print()

for child in classes:
    print(f"{child.__name__:<15}", end="")
    for parent in classes:
        print(f"{str(issubclass(child, parent)):<15}", end="")
    print()

print("\nGroupLeader MRO:")
for cls in GroupLeader.__mro__:
    print(cls.__name__)

print("\nExplanation:")
print(
    "GroupLeader inherits Student, and Student inherits Person. "
    "Therefore, a GroupLeader object is also a Student and Person."
)
print(
    "The MRO determines the order in which Python searches "
    "for methods. super() follows this order."
)
