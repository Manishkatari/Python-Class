
first = 'manish'
last ='katari'


#constructor function
pizza  =str('pro')


#concatination
fullname = first +''+last
print(fullname)
"""
this print the varabule data type
"""
print(type(fullname))


fullname += '(BTech)'

print(fullname)

#Casting a Number with a string 

#Float Data Type
flt = 3.28
flt =float(flt)
print(type(flt))


#complax Type

comp_value =5+3j
print(type(comp_value))
print(comp_value.real)
print(comp_value.imag)

#Built-in functions for numers

print(abs(flt))

import math 

print(math.pi)
print(math.sqrt(64))
print(math.ceil(flt))
print(math.floor(flt))



#  type convertion one type of data to another type
a =125
print (str(a))
print(float(a))

#Casting to String to a Number

if a <=125:
  print(a+''+"Pass")
  print ()
else :
  print (a+''+"Faild")