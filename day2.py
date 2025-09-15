import numpy as np
# arr = np.array([7,8,9,5,2,3,6,0,1,5,0,1])
# ra = arr.reshape(2,3,2)
# print(ra)
# print(ra.shape)
# print(ra.ndim)


# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

# print(arr.reshape(2, 4).base)
# print(arr.base)


#arr = np.array([7,8,9,10])

#arr = np.array([[1,8,9,10],[2,3,8,9]])

arr = np.array([[[7,8,9,10],[2,3,8,9]],[[7,8,9,10],[2,3,8,9]]])

# for x in arr:
#     for y in x:
#       for z in y:
#          print(z)

for idx , x in np.ndenumerate(arr):
    print(f"index:{idx} and value:{x}")
