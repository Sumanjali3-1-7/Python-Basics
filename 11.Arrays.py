                 #ARRAYS IN PYTHON#   
#Importing the array modules:
import array as arr    


# Creating an array:
Numbers = arr.array('i',[1,2,3,4,5])
print(type(Numbers))                 
print(Numbers)
#i = integer
#f = float
#u = string

#Accessing Array Eleemnts :
print(Numbers[0]) #1
print(Numbers[3]) #4
print(Numbers[-1]) #5

#Adding an Element in array:
#append():
Numbers.append(7)
print(Numbers)
#insert():
Numbers.insert(2,7)
print(Numbers)
#extend():
Numbers.extend([8,9])
print(Numbers)


#Deleting an elements:
#remove():
Numbers.remove(4)
print(Numbers)
#pop():
Numbers.pop(5)
print(Numbers)

#Updating an element:
Numbers[0]=10
print(Numbers)
 
#Looping through Arrays:
for i in Numbers:
    print(i)
    
#Basic Operations on Arrays:
print(len(Numbers))
print(max(Numbers))
print(min(Numbers))
print(sum(Numbers))