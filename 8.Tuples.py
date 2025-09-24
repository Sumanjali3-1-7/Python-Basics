                             #TUPLES#
#Examples:
coordinates =('x','y')
My_tuple = (10,20,30)
print(My_tuple)
print(type(My_tuple))

# #Creating a Tuple:
# #Empty Tuple
Empty = ()
# #Tuple with numbers:
N = (1,2,3,4,5,6)
# #Tuple with string:
S = ('A','B','C','a','b','c')
# #Tuple with mixed datatypes:
M =(24,34,'A','c',True,"False")
# #Tuple with single elements:
a = 10#int
print (type(a)) 
b = [10]#list
print(type(b))
c = (10,)#tuple
print(type(c))

# #Accessing Elements:
A = (10,20,30,40)
print(A[0])#10
print(A[1])#20
print(A[2])#30
print(A[3])#40
print(A[-1])#40
print(A[-2])#30
print(A[-3])#20
print(A[-4])#10

#Slicing the tuple:
A = (10,20,30,40)
print(A[1:3]) #20 30
print(A[:2])#10 20
print(A[-3:-1])#20 30

#Changing the values:
A[1]=50
print(A) #TypeError: 'tuple' object does not support item assignment
#append():
A = (10,20,30,40)
A.append(50)
print(A) #AttributeError: 'tuple' object has no attribute 'append'

#Length:
A = (10,20,30,40)
print(len(A))
print(sum(A))
print(max(A))
print(min(A))

#Concatination:
a = (2,3)
b = (5,4)
c = a+b
print(c)

#Repitition:
a = (3,4)
n = int(input("Enter the n value"))
b = a*n
print(b)

#Searching and Checking:
a = (2,3,4,5,6,7,8,9)
if 2 in a :
    print("Yes,it is present")
#in operator:
print( 3 in a )
#not in operator:
print( 5 not in a)
#index():
print(a.index(4))
#count():
print(a.count(7))
#sorting:
print(a.sort()) #AttributeError: 'tuple' object has no attribute 'sort'
#Reversing:
print(a.revere()) #AttributeError: 'tuple' object has no attribute 'revere'
##remove:
a.remove(5)
print(a) #AttributeError: 'tuple' object has no attribute 'remove'


