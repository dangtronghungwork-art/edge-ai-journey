import numpy as np

a = np.array([1, -2, 3, -4, 5, -6], dtype=np.int8)
b = np.array([7, 8, -9, 10, 11, -12], dtype=np.int8)

acc = np.int32(0)

for x, y in zip(a, b):
	acc += np.int32(x) * np.int32(y)

print(acc)
