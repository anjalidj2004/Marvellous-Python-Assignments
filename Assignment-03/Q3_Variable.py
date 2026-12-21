def fun():
    x = 10
    print(x)


fun()

print(x) #Error: NameError: name 'x' is not defined

#Variable x is declared inside the function fun() it is a local variable.
# It can be accessed inside the function only.
#When we try to access x outside the function, Python raises a NameError.