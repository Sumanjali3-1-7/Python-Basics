#Area of circle = pi*r**2
r = int(input("Enter r value"))
Area_of_circle = 3.14*r**2
print(Area_of_circle)
#Area of triangle = o.5*b*h
b = int(input("Enter base value"))
h = int(input("Enter height value"))
Area_of_triangle = 0.5*b*h
print(Area_of_triangle)
#finding squares and cubes of a number
a = int(input("Enter a value"))
square = a**2
cube = a**3
print("square of",a,"is:" ,square)
print("cube of",a, "is:" ,cube)
#coversions km-m,m-cm,
distance = 25#m
km = distance/1000
m = distance*1000
m1 = distance/100
cm = distance*100
print(km)
print(m)
print(m1)
print(cm)

#find the number whether it is even or odd
#Even = 0,2,4,6,8,10,..................
#Odd = 1,3,5,7,9,......................
num = int(input("Enter num:")) 
if num%2==0:
    print("Number is Even")
else:
    print("Number is Odd")
#Eligibility for voter ID check
Age = int(input("Enter Age:"))
Voter_ID = input("Show your Voter Id") 
if Age>=18 and Voter_ID=='yes':
    print("Yes your Major ")
elif Voter_ID=="yes":
    print("You can go for voting")
else:
    print("You are Minor you can't vote")

#Leap year or not
year = int(input("Enetr the year"))
if  (year%4==0 and year%100!=0) or year%400==0:
    print("It is a leap year")
else:
    print("It is not a leap year")