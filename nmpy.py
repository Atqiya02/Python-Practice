import numpy as np

arr = np.array([1,2,3,4]) #create a numpy array
print(type(arr))
print(arr)

arr1 =  np.array(26) #0D array
print(arr1)

arr2 = np.array([[1,2,3],[4,5,6]]) #2D array
print(arr2)
arr3 = np.array([[[1,2,3,],[4,5,6]],[[1,2,3],[4,5,6]]]) #3D array
print(arr3)

print(arr1.ndim)
print(arr2.ndim) #checking the number of dimensions
print(arr3.ndim)

arr3 = np.array([[[1,2,3,],[4,5,6]],[[1,2,3],[4,5,6]]]) #3D array
print(arr3[0,1,2]) #accessing an element in 3D array



arr4 = np.array([1, 2, 3, 4, 5])
x = arr4.copy() # copying the array where change main array.
arr[0] = 42

print(arr)
print(x)

arr5 = np.array([1, 2, 3, 4, 5])
z = arr5.view() # creating a view of the array where change both arrays.
z[0] = 31

print(arr5)
print(z)

X = np.array([1,2,3,4,5,6,7,8,9])
print(X.shape) # checking the shape of the .

Y = np.array([1,2,3,4,5,6,8,7])
Z =np.reshape(Y, (2,4)) # reshaping the array to 2 rows and 4 columns
print(Z)
 

