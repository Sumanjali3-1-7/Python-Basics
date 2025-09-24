                      #FILE HANDLING#
#       #READ#
# #Types of Read():
# #1.read()=>
# file = open("Student.txt","r")
# content = file.read()
# print(content)
# file.close()
# #2.readline()=>
# file = open("Student.txt","r")
# content = file.readline()
# content1 = file.readline()
# content2 = file.readline()
# print(content)
# print(content1)
# print(content2)
# file.close()
# #3.readlines()
# file = open("Student.txt","r")
# content = file.readlines()
# print(content)


    #WRITE#
file = open("Student.txt","w")
# write,writelines
file.write("Hello C++\n")
file.write("Hello python\n")
lines = ["Hello Sumanjali\n","Hello World\n","Hello Python\n","Hello Everyone\n"]
file.writelines(lines)
file.close()

     #APPEND#
file = open("Student.txt","a")
file.write("Hello cpp")     
file.close()
