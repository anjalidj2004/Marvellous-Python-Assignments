#Write a Python program to accept the user's name and age and display a message saying, "Hello name, you will turn age+1 next year."

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name, ", you will turn", age + 1, "next year.")


#input() accepts the user's name
#input() accepts the age
#int() converts the age from string to integer
#age + 1 calculates the age next year
#print() displays the final message