import numpy as np
np.random.seed(1234)

# x = np.array([1,2])
# y = np.array(3)
# sum = x+y
# print(sum)   # 3 is converted as [3,3] to match the dimension of the vector 

#gotchas:

a = np.array((1,2,3))
b = np.expand_dims(a,axis=1)
# c= a+b
# print(c) # here b is converted to [1,2,3] to match the dimension of the vector a
# print(c.shape)

#fix: 
a = a.reshape(-1,1)
c = a+b
print(c)