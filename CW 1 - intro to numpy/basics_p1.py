
import numpy as np

num1 = [1,4,6,7,9]
print(type(num1))

# - making a list an array
sampleArray = np.array(num1)
print(type(sampleArray))

sampleArray2 = np.array([1,4,6,7,9]) # - directly creating the list in the array

# - wrong because you can't analyze
wrongArray = np.array([1,4,6,7,9,"hi"])
print(wrongArray)
print(type(wrongArray))

# - auto filled ones and zeros in an array (ONLY 0's AND 1's)
zeroArray = np.zeros(5)
print(zeroArray)

oneArray = np.ones(5)
print(oneArray)

# - changing data type to float (naturally start in float)

floatArray = np.array([1,2,3,4,5], dtype = "f")
print(type(floatArray))
print(floatArray)

# - creating 2D array (list(s) inside a list)

twoD_array = np.array([[1,2],[3,4]])
print(twoD_array)
print(twoD_array.shape) # - number of rows and columns
print(twoD_array.ndim) # - number of dimensions (in this case 2D)
print(twoD_array.size) # - total number of items
print(twoD_array.nbytes)

# - wrong way to create a 2D array

'''
wrong2DArray = np.array([[1,4,2,3],[6,5,7]]) # - the totals in each sublist are not the same, the first one has 4 items and the second has 3
print(wrong2DArray)
'''

# - getting an array of numbers from 1 - 100

hundredArray = np.arange(1,100) # - it is exclusive, it doesn't count the last index
print(hundredArray)

# - array of EVEN numbers from 1 - 100

even100Array = np.arange(2,101,2)
print(even100Array)

# - getting a random arrangement of numbers

randomArray = np.random.permutation(np.arange(1,11))
print(randomArray)

randomNum = np.random.randint(1,40)
print(randomNum)

# - getting random array with specified dimensions

randArray = np.random.rand(2,3)
print(randArray)

newArray = np.arange(1,10).reshape(3,3)
print(newArray)

nextArray = np.arange(1,37)
print(nextArray)

nextArray2 = nextArray.reshape(2,18)
nextArray3 = nextArray.reshape(3,12)
nextArray4 = nextArray.reshape(4,9)
nextArray5 = nextArray.reshape(6,6)
print(nextArray2)
print(nextArray3)
print(nextArray4)
print(nextArray5)

# - sorting a not sorted array

newArray2 = np.random.permutation(np.arange(1,50))
print(newArray2)

sortedArray = np.sort(newArray2)
print(sortedArray)