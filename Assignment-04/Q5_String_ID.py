s = "Python"
print(id(s))

s = s + "3"
print(id(s))

  #The id() value changes because strings are immutable and modifying a string creates a new object