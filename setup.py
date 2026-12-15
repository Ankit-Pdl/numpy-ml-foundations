import numpy as np
np.random.seed(1234) # Set the random seed for reproducibility

#scalar
x= np.array(6)
print("x:",x)
print("x.ndim",x.ndim)# print dimension of x
print("x.shape",x.shape) # print shape of x
print("x.size",x.size)# print size of x
print("x.dtype",x.dtype)
print("---------------------------------------------------")
#vector
y = np.array([1,2,3,4,5])
print("y:",y)
print("y.ndim",y.ndim)
print("y.shape",y.shape)
print("y.size",y.size)
print("y.dtype",y.dtype)
print("---------------------------------------------------")
#matrix
z = np.array([[1,2,3],[4,5,6]])
print("z:",z)
print("z.ndim",z.ndim)
print("z.shape",z.shape)
print("z.size",z.size)
print("z.dtype",z.dtype)

print("---------------------------------------------------")
#3d tensor
a = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print("a:",a)
print("a.ndim",a.ndim)
print("a.shape",a.shape)
print("a.size",a.size)
print("a.dtype",a.dtype)

#function to create a tensor of given shape and fill it with random values
print("---------------------------------------------------")
print("np.zeros((2,2)):\n",np.zeros((2,2)))#Creates an array filled with zeros
print("np.ones((2,2)):\n", np.ones((2,2))) #Creates an array filled with ones
print("np.eye((2)):\n",    np.eye((2)))  #returns a 2-D array with ones on the diagonal and zeros elsewhere
print("np.random.random((2,2)):\n",np.random.random((2,2)))
