ba = bytearray([65, 66, 67])
ba[0] = 97
print(ba)

 #- The first element is changed from 65 to 97.
 #- 97 represents the lowercase letter a in ASCII.
 #- The value is successfully modified because bytearray is mutable.