class Student:
    college = "FKTBP VNU"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year

        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        return year - self.birth_year


print("Teodorovych Oskar, IT-32")

student1 = Student("Oskar", "Teodorovych", "IT-32", 2007)
student2 = Student("Andrii", "Kovalenko", "IT-32", 2006)

print("College through class:", Student.college)
print("College through object:", student1.college)

# Зміна атрибута через перший об'єкт
student1.college = "My personal college"

print("After changing college:")
print("Student 1:", student1.college)
print("Student 2:", student2.college)

print("Number of students:", Student.count)

print("\nstudent1.__dict__:")
print(student1.__dict__)

print("\nstudent2.__dict__:")
print(student2.__dict__)

print("\nStudent.__dict__:")
print({
    "college": Student.college,
    "count": Student.count
})

print("\nExplanation:")
print(
    "college is a class attribute. "
    "When college is assigned through student1, "
    "a separate instance attribute is created."
)
print(
    "Therefore, student2 still uses the class attribute."
)
