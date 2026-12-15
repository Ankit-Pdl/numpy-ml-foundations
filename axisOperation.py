import numpy as np
np.random.seed(1234)

x= np.array([[5,6],[7,8]])
# print(x)
# print("sum: ",np.sum(x))
# print(" Across Row sum: ",np.sum(x, axis = 0))
# print("Across columns Sum: ",np.sum(x,axis =1))

print(x)
print("Max value of all:",np.max(x))
print("The minimum value of all is:",np.min(x))
print("Across rows axis ",np.min(x,axis=0))
print("across columns axis:",np.min(x,axis = 1))
