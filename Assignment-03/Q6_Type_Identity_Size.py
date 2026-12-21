import sys

value = input("Enter a value: ")

print("Value:", value)
print("Data type:", type(value))
print("Memory identity:", id(value))
print("Size in bytes:", sys.getsizeof(value))