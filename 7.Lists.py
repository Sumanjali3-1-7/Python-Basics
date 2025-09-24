             #LISTS#             
#Collection Data Types
list_1 = [10,20,30,40,50]
fruits = ['apple','banana','mango']
list2=[10.1,20.3,30.9]
list3=[True,False,True]
list4=[10,20.2,"hello",True,"False"]
print(list4)

#Accessing Elements
list1=[10,20,30,40,50]
#Index
print(list1[0])
print(list1[1])
print(list1[2])
print(list1[3])
print(list1[4])
#By using Negative values
print(list1[-4])
print(list1[-3])
print(list1[-2])
print(list1[-1])

#Slicing
print(list1[1:3])
print(list1[-4:2])
print(list1[-4:-2])
slc1=["PSPK",'Prabhas',"Balayya","Bob","Bhai"]
print(slc1[:3])
print(slc1[1:4])
print(slc1[:-3])

#Adding 
#1.Append
kalkicast=["Prabhas","Kamal Hasan","Amitha Bachan","Deepika","SSR"]
print(kalkicast)
kalkicast.append("Deesha patani")
print(kalkicast)

#2.Insert
kalkicast=["Prabhas","Kamal Hasan","Amitha Bachan","Deepika","SSR"]
kalkicast.insert(2,"Vijay")
print(kalkicast)

#Extending
kalkicast.extend(["Anudeep","Mrunal","Bujji"])
print(kalkicast)
#example
kalkicast=["Prabhas","Kamal Hasan","Amitha Bachan","Deepika","SSR"]
kalkicast.append("Deesha patani")
kalkicast.insert(2,"Vijay")
kalkicast.extend(["Anudeep","Mrunal","Bujji"])
kalkicast.insert(5,"Brahmanandham")
print(kalkicast)

#Removing elements in list
kalkicast.remove("Mrunal")
print(kalkicast)
kalkicast.pop(6)
print(kalkicast)
kalkicast.clear()
print(kalkicast)

#Changing the Elements:
kalkicast=["Prabhas","Kamal Hasan","Amitha Bachan","Deepika","SSR"]
kalkicast[1]="Sandeep Rv"
print(kalkicast)

#Mathematical Operations in lists:
#Concatenation
a=[1,2]
b=[3,4]
c=a+b
print(c)

#Repetition
a=[1,2]
n=int(input("Enter n value"))
b=a*n
print(b)

#Searching and checking
a=[2,4,6,8,10,12,14]
if 2 in a:
    print("Yes item is present in list")

#not  in operator 
print(3 not in a)

#index():
print(a.index(8))

#count():
a=[2,4,6,8,10,12,14]
cnt=0
print(a.count(8))
for i in range(10):
    if 0 == 8 :        
        cnt = cnt+1
print(cnt)

#Sorting
st=[25,12,5,31,13,18,7,45,8,55,68]
st.reverse()#[68,55,8,45,7,18,13,31,5,12,25]
print(st)
#AO=[5,7,8,12,13,18,25,31,45,55,68]
st.sort()
print(st)
#DO=[68,55,45,31,25,18,13,12,8,7,5]
st.reverse()
print(st)
#Do by not using AO
st1=[25,6,4,7,10]#25,10,7,6,4
st1.sort(reverse=True)
print (st1)

#Copying the list:
Frnd1=["A","C","D","A","D","B","B","C","C","A","A"]
Frnd2= Frnd1.copy()
print(Frnd2)
Frnd2[2]="B"
print(Frnd2)

#Built-in Functions with loops:
st=[25,12,5,31,13,18,7,45,8,55,68]
print(len(st))
print(max(st))
print(min(st))
print(sum(st))

#Split
a = "Hello World to the python programming"
b = a.split()
print (b)

#Multiple values using input data to the list:
a=list(map(int,input("enter multiple values:").split()))# 10 20 30 40 50
a.sort()
print(a)#[10,20,30,40,50] #integer values

b=input("Enter multiple values").split() # 10 20 30 40 50 
print(b) #['10','20','30','40','50'] #string values

#Traversing a list:
#accessing the elements using a loop
cars = ["Thar","Jaguer","Audi","BMW"]
for car in range(0,4):
    print("cars=",car)
    
#using index with for loops:
a = len(cars) #4
for i in range(0,a):
    print("cars",i,cars[i])
    
#Adding elements using for loop:
list1=[]
n = int(input("Enter the number of list values:"))
for i in range(0,n):
    a = input("Enter the list values:")
    list1.append(a)
print(list1)    

#Give the input values to the lists from 0 to 10
list1=[]
n = int(input("Enter n value:"))
for i in range(n):
    list1.append(i)
print(list1)

#Sum of list items = 10 20 30 40 50 without using sum():
list1=[10,20,30,40,50]
sum=0
for i in list1:
    sum+=i
print(sum)

#Convert ["p","y","t","h","o","n"] to python
list1=['p','y','t','h','o','n']
word=""
for i in list1:
    word+=i
print(word)

#Find the maximum and minimum number from list without using max() and min():
list1=[7,18,12,31,45,17,10,23,229,227]
list1.sort()
print(list1)  #[7, 10, 12, 17, 18, 23, 31, 45, 227, 229]
print("Maximum of list", list1[9])
print("Minimum of list", list1[0])

#Find the maximum and minimum number from list without using max() , min() and sort():
list1=[52,7,18,12,31,45,17,10,23,229,227]
max1 = list1[0]#229
min1 = list1[0]#7
for num in list1 : 
    if num > max1:
        max1 = num
    if num < min1:
        min1 = num
print(max1)
print(min1)

#Searching for an element in a list:
Names = ['Malla Reddy Sir','Reventh Reddy','Modi','Rahul Gandhi']
searching_name = input("Enter the name to be found")
Found = False
for i in Names:
    if searching_name == i:
        Found = True
        
if Found:
    print("Yes")
else:
    print("No")
    
#Count even and odd numbers:
Numbers = [7, 10, 12, 17, 18, 23, 31, 45, 227, 229]
even_count = 0 #e=3
odd_count = 0 #o=7
for i in range(len(Numbers)):
    if Numbers[i]%2 == 0:
        even_count+=1
    else:
        odd_count+=1
print("Number of even numbers are:",even_count)
print("Number of odd numbers are:", odd_count)

#Reversing a list without reverse:
Numbers= [7, 10, 12, 17, 18, 23, 31, 45, 227, 229]
l = len(Numbers)
r_Numbers = []
for i in range(l-1,-1,-1):
    r_Numbers.append(Numbers[i])
print(r_Numbers)

#Removing all negative numbers using loop:
numbers = [-56,-9,2,-8,-30,30,45,23,-19,72,-55,-18,7,0]
positive_list=[]
for i in range(len(numbers)):
    if numbers[i] >= 0:
        positive_list.append(numbers[i])
print(positive_list)

#Multiply each element in the list with 2:
numbers=[3,25,24,16,10,5,23]
m = int(input("Enter the number to be multiplied:"))
After_multiplication = []
for i in numbers:
    After_multiplication.append(i*2)
print(After_multiplication)

#PRACTICE PROBLEMS
# 1.Write a program to find the average of all numbers in a list? 
list1 = [3,25,24,16,10,5,23]
sum = 0
for i in list1:
    sum+=i
print(sum/len(list1))

# 2.Count how many positive, negative, and zero values are in a list?
list1 = [-56,-9,2,-8,-30,30,45,23,-19,72,-55,-18,7,0]
positive_count = 0 #6
negative_count = 0 #7
zerovalues = 0 #1
for i in range(len(list1)):
    if list1[i] > 0:
      positive_count+=1
    if list1[i] < 0:
      negative_count+=1
    if list1[i] == 0:
        zerovalues+=1
print("Number of positive values:",positive_count)   #6
print("Number of negative values:",negative_count)   #7
print("Number of zero values:",zerovalues)   #1

#3.Remove duplicate elements from a list?
list1=[3,4,3,5,2,3,4,6,9,7]
list2=[]
for i in list1:
  if i not in list2:
    list2.append(i)
print(list2)

# 4.Write a program to seperate even and odd numbers into two new lists?
list1 = [3,24,25,16,10,5,7,1,12,]
Even_Numbers = []
Odd_Numbers = []
for i in range(len(list1)):
  if list1[i]%2==0:
    Even_Numbers.append(list1[i])
  else:
    Odd_Numbers.append(list1[i])
print(Even_Numbers)
print(Odd_Numbers)

# 5.Take a list of names and print the longest name?
Names = ['Sumanjali','Sneha','Susmitha','Nagamani','Rambabu']
len1 = ""
for i in Names:
  if len(i) > len(len1):
    len1 = i
print(len1)