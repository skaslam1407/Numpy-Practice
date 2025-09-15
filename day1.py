#NumPy is a Python library used for working with arrays.
#In Python we have lists that serve the purpose of arrays, but they are slow to process.


import numpy as np

# arr = np.array([4,5,6.,8])

# print(type(arr))

# print(np.__version__)

# arr1 = np.array((7,8,9))
# print(arr1)


# a1 = np.array(42)
# a2 = np.array([4,5,8])
# a3 = np.array([[1,2],[7,8]])
# d = np.array([[[1, 2, 3], [4, 5, 6]]],ndmin=5)

# print(a1.ndim)
# print(a2.ndim)
# print(a3.ndim)
# print(d.ndim)


# arr = np.array([7,8,9,4])
# print(arr)

# print(arr[0])
# print(arr[1])
# print(arr[2])
# print(arr[3])

# arr = np.array([[4,5],[8,9]])
# #print(arr.ndim)

# print(arr[0,0]) #4
# print(arr[0,1])  #5
# print(arr[1,0]) #8
# print(arr[1,1]) #9

# arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

# print(arr[0, 1, 2])
# print(arr[1,1,2])


# arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

# print(arr[1, 1:4])

# arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

# print(arr[0:2, 2])

# arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

# print(arr[0:2, 1:4])


# arr = np.array(['apple', 'banana', 'cherry'])

# print(arr.dtype)

# arr = np.array([1, 2, 3, 4], dtype='i4')

# print(arr)
# print(arr.dtype)


# arr = np.array([1.2,2.2,3.3],dtype="i")

# #print(arr.astype(int))
# print(arr)


# arr = np.array([1, 0, 3])

# newarr = arr.astype(bool)

# print(newarr)
# print(newarr.dtype)


# arr = np.array([7,8,9])
# carr = arr.copy()

# print(arr)
# carr[2] = 6
# print(carr)

arr = np.array([[1,2,5],[7,6,3]])
x = arr.view() 
y = arr.copy()

print(x.base)
print(y.base)

print(arr.shape)