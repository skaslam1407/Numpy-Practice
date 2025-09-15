import numpy as np

arr = np.array(1)
print(arr.ndim)

a = np.array(42)
print(a.item())  # 42 (Python int)


print(type(a))   # <class 'int'>
b = np.array(42)
print(type(b))   # <class 'numpy.ndarray'>
print(b.shape)   # ()