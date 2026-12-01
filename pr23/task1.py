from exporters import Exporter

print("Teodorovych Oskar, IT-32")

print("Trying to create abstract Exporter:")

try:
    exporter = Exporter()
except TypeError as error:
    print("error:", error)

print("\nExplanation:")
print(
    "Exporter is an abstract class. "
    "It cannot be instantiated until all abstract "
    "methods are implemented in a child class."
)
