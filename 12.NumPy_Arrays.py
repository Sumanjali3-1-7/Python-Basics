                      #NUMPY ARRAYS#
import numpy as np
import array as arr
#Creating an array with numpy:
#1D Array:
A1D = np.array([1,2,3,4,5])
print(A1D)#[1 2 3 4 5]
#2D Array:
A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D)#[[1 2 3]
#           [4 5 6]
#           [7 8 9]] 

#Methods and operations in Numpy Arrays:
#1.Basic Array information methods:
A = np.array([1,2,3,4,5])
#ndim:
print(A.ndim)#1
print(A2D.ndim)#2
#Shape:
print(A2D.shape)#(3,3)
#Size:
print(A2D.size)#9
#dtype:
print(A2D.dtype)#int64

import numpy as np 
#2.Creating an array with numpy:
#Zeros:
print(np.zeros(6))#[0. 0. 0. 0. 0. 0.]
#Ones:
print(np.ones(12))#[1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
#arange:
print(np.arange(1,11,1))#[ 1  2  3  4  5  6  7  8  9 10]
print(np.arange(0,11,2))#[ 0  2  4  6  8 10]
print(np.arange(1,11,2))#[1 3 5 7 9]
#linspace:
print(np.linspace(0,1,3))#[0.  0.5 1. ]

import numpy as np
#Mathematical Operations:
A = np.array([1,2,3,4,5])
print(A+6)
print(A-1)
print(A*2)
print(A/2)
print(A//2)
print(A**6)

#Aggregate Functions:
A = np.array([1,2,3,4,5])
#Sum():
print(np.sum(A))#15
#Mean():
print(np.mean(A))#3
#Max():
print(np.max(A))#5
#Min():
print(np.min(A))#1
#Median():
print(np.median(A))#3
#std:
print(np.std(A))#1.4142135623730951
#Cummulative product(cumprod):
print(np.cumprod(A))#[  1   2   6  24 120]

#Matrix Operations:
Mat1 = np.array([[1,2,3],[4,5,6],[7,8,9]])#[[1 2 3]]
#                                            [4 5 6]
#                                            [7 8 9]]
Mat2 = np.array([[9,8,7],[6,5,4],[3,2,1]])#[[9 8 7]]
#                                            [6 5 4]
#                                            [3 2 1]]
print(Mat1+Mat2)#[[10 10 10]
#                 [10 10 10]
#                 [10 10 10]]
print(Mat1*Mat2)#[[ 9 16 21]
#                 [24 25 24]
#                 [21 16  9]]
print(Mat1**2)#[[ 1  4  9]
#               [16 25 36]
#               [49 64 81]]
#Multiplication of matrices:
print(np.dot(Mat1,Mat2))#[[ 30  24  18]
#                         [ 84  69  54]
#                         [138 114  90]]
#Transpose:
print(np.transpose(Mat1))#[[1 4 7]
#                          [2 5 8]
#                          [3 6 9]]