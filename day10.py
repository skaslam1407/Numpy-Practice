import numpy as np

# def myadd(x, y):
#   return x+y

# myadd = np.frompyfunc(myadd, 2, 1)

# print(myadd([1],[8]))

# print(type(np.add))

# print(type(np.concatenate))



# if type(np.add) == np.ufunc:
#   print('add is ufunc')
# else:
#   print('add is not ufunc')

a1 = np.array([20,30,40,60])
a2 = np.array([4,5,6,8])
ar = np.add(a1,a2)
ar = np.subtract(a1,a2)
mr = np.multiply(a1,a2)
mr = np.divide(a1,a2)
mr = np.power(a1,a2)
mr = np.mod(a1,a2)
mr = np.divmod(a1,a2)
mr = np.remainder(a1,a2)
print(mr)

arr = np.arange(1, 10)

print(np.log2(arr))
print(np.log10(arr))

from math import log

nplog = np.frompyfunc(log, 2, 1)

print(nplog(100, 15))