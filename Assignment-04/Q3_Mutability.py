
lst = [10, 20, 30]

tpl = (10, 20, 30)

lst[0] = 100

tpl[0] = 100 #Error: 'tuple' object does not support item assignment

#- The list allows modification because it is mutable
#The tuple does not allow modification because it is immutable
#Therefore, Python raises a TypeError when we try to change a tuple element
