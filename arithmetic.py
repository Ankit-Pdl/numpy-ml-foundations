import numpy as np
np.random.seed(1234)

x= np.array([[1,2],[3,4]],dtype = np.float64)
y =np.array([[5,6],[7,8]],dtype = np.float64)
print("addition: ", np.add(x,y))
print("multiplication: ", np.multiply(x,y))
print("Division: ", np.divide(x,y))
