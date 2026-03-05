#In Python array is not a builtin.
#It has sperate are array module.
#Array's are sequence type.
#Arrays can have elements of limited type
#Arrays must homogenous values

from array import *

val = array('i', [1,2,3,4,5,6])
print(val)

for i in val:
    print(i, end=" ")

print(len(val))

val.insert(0,19)

for i in val:
    print(i, end=" ")


val.append(100)
print()

for i in val:
    print(i, end=" ")

val[0] = 100

print()

for i in val:
    print(i, end=" ")

copyArray = array(val.typecode , (x*2 for x in val))

print()
for i in copyArray:
    print(i, end=" ")

copyArray.remove(10)

print()
for i in copyArray:
    print(i, end=" ")

#Slicing
start = 2
end = 5
a = val[start: -2] #slicing

print()
for i in a:
    print(i, end=" ")

abc = val[::-1]
print()
for i in abc:
    print(i, end=" ")

# arr = array('i', [])

# n = int(input("Enter the number of Elements:"))

# for i in range(n):
#     arr.append(int(input('Enter next i/p')))

# print(arr)

i = val.index(5)
print()
print(i)


#NUMPY:

import numpy as np
val = np.array([1,2,3,4])
print()
print(val)