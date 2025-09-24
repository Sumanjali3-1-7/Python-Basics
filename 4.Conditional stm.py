               #CONDITIONAL STATEMENTS#
#if condition:
X = 10
if X>5:
    print("Yes X is greater than 5")
    
#else condition:
X = 10
if X>20:
    print("Yes X is greater than 20")
else:
    print("Not valid")
    
#if-elif-else conditions:
X=10
if X>20:
     print("Yes X is greater than 20")
elif X>5:
    print("Yes X is greater than 5")
elif X>7:
    print("Yes X is greater than 7")
else:
    print("Not valid")
    
#Examples using this conditions:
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