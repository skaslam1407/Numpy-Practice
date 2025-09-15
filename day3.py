
import numpy as np
# arr1 = np.array([7,8,9])
# arr2 = np.array([1,8,8])

# arr3 = np.concatenate((arr1,arr2))
# print(arr3) 

# arr1 = np.array([[1, 2], [3, 4]])

# arr2 = np.array([[5, 1], [7, 8]])

# arr = np.concatenate((arr1, arr2), axis=1)

# print(arr)

# arr1 = np.array([1, 2, 3])

# arr2 = np.array([4, 5, 6])

# arr = np.hstack((arr1, arr2))

# print(arr)


# arr1 = np.array([1, 2, 3])

# arr2 = np.array([4, 5, 6])

# arr = np.vstack((arr1, arr2))

# print(arr)

arr1 = np.array([1,2,3,8,10])

# arr2 = np.array([4, 5, 6])

# arr = np.dstack((arr1, arr2))

# print(arr)
# print(arr.ndim)

# newarr = np.array_split(arr1, 3)
# print(newarr)

# arr = np.array([1, 2, 3, 4, 5, 6])

# newarr = np.array_split(arr, 3)

# print(newarr[0])
# print(newarr[1])
# print(newarr[2])

# print(np.where(arr == 4))
# print(np.where(arr%2 == 0))
# print(np.where(arr%2 == 1))


# arr = np.array([6, 5, 8, 9])

# print(np.sort(arr))

# x = np.searchsorted(arr, 7)

# print(x)

# arr = np.array([1, 2, 3, 4, 5, 6, 7])

# fil_arr = []

# for x in arr :
#     if x%2 == 0:
#         fil_arr.append(True)
#     else:
#         fil_arr.append(False)

# new_arr = arr[fil_arr]

# print(new_arr)


arr = np.array([41, 42, 43, 44])

filter_arr = arr%2 == 0 

newarr = arr[filter_arr]

print(filter_arr)
print(newarr)