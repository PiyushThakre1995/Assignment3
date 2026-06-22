import sys

# Take input from user
a = input("Enter a value: ")

# By default, input() returns a string
print("Data Type:", type(a))

# Memory address using id()
print("Memory Address:", id(a))

# Size in bytes using sys.getsizeof()
print("Size in Bytes:", sys.getsizeof(a))
