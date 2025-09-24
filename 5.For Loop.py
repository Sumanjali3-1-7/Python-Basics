                        #FOR LOOP#
#syntax
#for variable in seq:
#  code block
#range(start value(0),end value)
for i in range(1,6,1):
    print(i)
#print the numbers from 9 to 27
for i in range(9,28):
    print(i)
#using defualt value print the numbers upto 15
for i in range(16):
    print(i)
#print from 10 to 1
for i in range(10,0,-1):
    print (i)
#print the even numbers from 0 to 20
for i in range(0,22,2):
    print(i)
#print odd numbers feom 1 to 20
for i in range(1,20,2):
    print(i)
#print squares of a number upto 6
for i in range(1,101):
    print("square of",i,"is",i*i)

#LIST
fruits = ["apple","mango","banana"]
for fruit in fruits:
    print(fruit)
#string
fruit = "apple"
for i in fruit:
    print(i)

#5 table 
for i in range(1,11):
    print("5 x",i,"=",i*5)
#7 table
for i in range(1,11):
    print("7 x",i,"=",7*i)
#1+2+3+4+5+6+...........+25=?
# sum=0
for i in range(1,26):
    sum+=i
    print(sum)
for i in range(1,10):
    if i == 6:
        break
    else:
        print(i)
for i in range(1,10):
    print(i)
    if i==5:
        continue
for i in range (1,10):    #Odd numbers
    if i%2==0:
        pass
    else:
        print(i)
for i in range(1,10):  #Even numbers
    if i%2!=0:
        pass
    else:
        print(i)
