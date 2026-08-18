import numpy as np

arr = np.array(76)
arr2 = np.array([1, 2, 3, 4, 5])        #we can also define a min or max dimensiona to arry ndmin=n, ndmax=n
arr3 = np.array([[1,2], [4,6]])
arr4 = np.array([[[1,2,3,4,5],[6,7,8,9,10]]])

# print(arr)
# print(arr.ndim)
print(arr2)
print(arr2.ndim)
print(arr2[1])    #access eleemnts of array using slicing
print(arr2[-1]) # negative indexing access
# print(arr3)
# print(arr3.ndim)
print(arr3[1,1])     # accessing 2-d array elements
print(arr4[0,1,1])  # accessing 3-d array elements

# print(type(arr))

#datatypes in numpy
# i - integer
# b - boolean
# u - unsigned integer
# f - float
# c - complex float
# m - timedelta
# M - datetime
# O - object
# S - string
# U - unicode string
# V - fixed chunk of memory for other type ( void )


#The NumPy array object has a property called dtype that returns the data type of the array:

print(arr2.dtype)

arr6 = np.array(['Aniket','viki'])
print(arr6.dtype
      )


















# pandas, matpoltlib