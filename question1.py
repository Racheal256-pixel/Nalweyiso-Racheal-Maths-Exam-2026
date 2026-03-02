#    (a)
#Import libraries 
import numpy as np

#Matrix X
X = np.array([[25, 2], [5, 26], [3, 7]])

# print the output of shape
print("Shape: ",X.shape)


#        (b)
#Transpose of the array
X_transposed = X.T
print("Transponse: ",X_transposed)

# (c)
#  New n-darray of X

X_scaled = X * 3

print("X_scaled: ",X_scaled)
print("X_scaled's Shape: ",X_scaled.shape)


#   (d)
# New matrix A
A = np.array([[3, 4], [5, 6], [7, 8]])

# Matrix multiplication of X and A
A_X = X*A
  

# Print the results of Matrix multiplication of X and A
print("Matrix X * A:\n", A_X)
# print("Shape of X * A:", A_X.shape)


#        (e)
# Compute the inverse of A_X
try:
    A_X_inv = np.linalg.inv(A_X)
    print("\nInverse of A_X:\n", A_X_inv)
    print("Shape of A_X inverse:", A_X_inv.shape)
except np.linalg.LinAlgError:
    print("\nMatrix A_X is singular (non-invertible).")