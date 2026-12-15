# #extracting specific values from our tensor using indexing techniques
# import numpy as np
# x= np.array([1,2,3])
# print(x[0])
# x[0] = 0 #mutable item
# print(x)
# print("---------------------------------------------------")
# #slicing

# y= np.array([[1,2,3],[4,5,6],[7,8,9]])
# print("y dimension:",y.ndim)
# print(y)
# print("y column 1:", y[:,1])
# print("y row 2:",y[2,:])
# print("x rows 1,2 and column 0,1:",y[1:2,0:1]) #array[row_start:row_end, column_start:column_end]
# print ("x rows 0,1 & cols 1,2: \n", y[0:2, 1:3])
# print("---------------------------------------------------")
# print("integer array indexing:")
# #integer array indexing
# a= np.array([[1,2,3],[4,5,6],[7,8,9]])
# rows_to_get = np.array([0,1,2])
# columns_to_get = np.array([0,1,2])
# print("indexed values: ",a[rows_to_get,columns_to_get])

#boolean array indexing\
import numpy as np
np.random.seed(1234)
print("---------------------------------------------------")
print("boolean array indexing:")
b = np.array([[1,2],[3,4],[5,6]])
print(b[b>2]) #returns all values greater than 2
print("b>2:",b>2) # returns true if the condition is true


