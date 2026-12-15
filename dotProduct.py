import numpy as np
np.random.seed(1234)

#dot products or matrix multiplication

a = np.random.random((2,3))
b = np.random.random((3,2))
c = a.dot(b)
print(f"{a.shape}.{b.shape} = {c.shape}")
print("the dot product is:\n",c)
