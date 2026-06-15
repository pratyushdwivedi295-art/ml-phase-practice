import numpy as np
# arr=np.array([1,2,3,4,5])
# print(arr[1:4])

#2d array
# arr_2D=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(arr_2D[1,2])

# print(arr_2D[2, :])
# print(arr_2D[:, 0])

#elemets from 1st and 2nd row and 2nd and 3rd column
# print(arr_2D[0:2, 1:3])



#boolean indexing

arr=np.array([
    1, 2, 3,4,5])
print(arr[arr > 3])
print(arr[arr %2 ==0])
