                    #FUNCTIONS#
def greet(name,branch): #function name
    print("Hello world!",name,branch) 
greet("Sumanjali","CSE AIML") #Calling a function

#Passing Parameters and Arguments:
def greet(name,Roll_No): #name = parameter
    print("Hello",name,"Your Roll No is",Roll_No)
greet("Sumanjali","D0")
#Same task without function :
Name = "Sumanjali"
print("Hello",Name)

#Types of Function Arguments:
#1.Positional Arguments:
def greet(rollno,name):
    print("Hello !",name,",Your Roll No is",rollno)
greet("D0","Sumanjali")

#2.Keyword Arguments:
def greet(rollno,name):
    print("Hello !",name,",Your Roll No is",rollno)
greet(name="Sumanjali",rollno="D0")

#3.Default Argument:
def greet(name = "Student"):
    print("Hello",name)
greet()
greet(name="Sumanjali")

#4.Variable-Length Arguments:
#1.*args:
#L=10,20,30,40,50
def sum1(*List1):
    sum2 = 0
    for i in range(len(List1)):
        sum2 = sum2 + List1[i]
    print(sum2)
    print(type(List1))
sum1(10,20,30,40,50)
#2.**kwargs:
def details(**info):
    for i,j in info.items():
        print(i,":",j)
details(Name="sumanjali",Rollno = "D0",Branch = "CSE AIML")

#Scope of the Variable:
#examples:
X = 10 #Global Variable
def variable1():
    Y = 5 #Local Variable
    print("Inside variable1 function",X,Y)
variable1()
def variable2():
    print("Inside variable2 function",X,)
variable2()

print("outside function",X,)

#Lambda Function:

#Normal Function:
def sqe(a):
    print(a*a) #25
sqe(5) 

#Lambda Function:
squ = lambda a:a*a
print(squ(5)) #25