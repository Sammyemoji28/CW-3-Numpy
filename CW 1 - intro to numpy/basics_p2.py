
import numpy as np

array = np.random.permutation(np.arange(1,20))
print(array)

# - using slicing to print a section of the list/array

print(array[4:14]) # - the colon (:) is the slice operator
print(array[:11])
print(array[11:])
print(array[:]) # - slicing the list but still printing everything
print(array[0:20:2]) # - 3 parts; [start:end:steps]
print(array[::2])
print(array[::-1]) # - reversing the list

# - slicing 2D arrays

array2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(array2D)

print(array2D[0:2]) # - picked first 2 rows and all columns
print(array2D[1:3,1:3]) # - 2nd through last rows and columns too

# - conditional selection

a1 = np.array([1,2,3,6,6,4,5,6,6,6,6,6,7,8,9,6,6,10])
evenArray = a1[a1 % 2 == 0] # - % is the *MOD SYMBOL*
print(evenArray)

# - comparing with a value

newArray = a1[a1 == 6]
print(newArray)

# - selection by index

newArray2 = a1[[2,8,12,17]]
print(newArray2)

newArray3 = a1[a1 < 5]
print(newArray3)

# - opperations on array
# - addition (adding 1 to each element)

a1 += 1
print(a1)

# - subtractions

a1 -= 2
print(a1)

# - same thing goes for multiplication and division

s1 = np.array([1,2,3,4,5])
s2 = np.array([6,7,8,9,10])
s3 = s1 + s2
print(s3)

# - this will not work because the array sizes are different

'''
s4 = np.array([28,3,65,123,5,32])
s5 = np.array([12,32,45,56])
s6 = s4 + s5
print(s6)
'''

# - applying a function on all the items in an array
# - equation 2x + 5
def solve(val):
    return 2*val + 5

x = np.array([12,13,2,7,10,6,11,3])
y = solve(x)
print(y)