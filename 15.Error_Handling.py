                     #ERROR HANDING#
#Types of exception un python:
#1.ZeroDivisionError:
# #/
try:
   a = int(input("Enter the numerator:"))
   b = int(input("Enter the dinominator:")) 
   c=a/b
   print(c)
except ZeroDivisionError:
    print("The values given is invalid because dinominator should not be zero")
# #//
try:
   a = int(input("Enter the numerator:"))
   b = int(input("Enter the dinominator:")) 
   c=a//b
   print(c)
except ZeroDivisionError:
    print("The values given is invalid because dinominator should not be zero")
# #%
try:
   a = int(input("Enter the numerator:"))
   b = int(input("Enter the dinominator:")) 
   c=a%b
   print(c)
except ZeroDivisionError:
    print("The values given is invalid because dinominator should not be zero")

try:
    i = 3
    n = int(input("Enter the n value:"))
    if i%n == 0:
        print("Yes, number is multiple of",n)
    else:
        print("No, number is not multiple of",n)

except ZeroDivisionError:
    print("Error: Division by Zero is not possible")

# #2.value Error:
try:
    rollno = int(input("Enter your rollno:"))
except ValueError:
    print("Error: Given value is not in an Integer data type")

#3.Index Error:
try:
    List = [1,2,3,4,5]
    print(List[int(input("Enter index value"))])
except IndexError:
    print("Error:Index value not found")
    
#4.Key Error:
try:
    Dict = {"Name":"Suma","Roll no":"D0"}
    print(Dict["age"])
except KeyError:
    print("Error: the given key is not from the dict")
    
#5.Type Error:
try:
    List = [10,20,30]
    Sum = List + 5
    print(Sum)
except TypeError:
    print("Error: Invalid Type Operation")

# #6.NameError:
# try:
#     print(Sumanjali)
# except NameError:
#     print("Variable not declared")

#7.FileNotFoundError:
try:
    file = open("detail.txt","r")
    print(file.read())
except FileNotFoundError:
    print("Error: File is not Found in the system")
finally:
    print("program is executed")
