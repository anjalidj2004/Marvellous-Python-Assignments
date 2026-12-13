a = 10
b = 10

print(id(a))
print(id(b))
print(id(a) == id(b)) #Python commonly reuses small integer objects, so both variables may refer to the same object. Therefore, their id() values are the same


a = [10]
b = [10]

print(id(a))
print(id(b))
print(id(a) == id(b)) #Both lists contain the same value, but they are created as two separate objects. Therefore, their id() values are different