                    #DICTIONARY#                   
#Syntax:
My_dict = {
    "key1":"value1",
    "key2":"value1",
    "key3":"value1",
    "key4":"value1"
}
print(My_dict)        
            
#Characteristics of dictionary:
#Key-Value Pairs:
A = {"N":"Suma","N1":"Anjali"}
print(A)

#Keys must be immutable:
My_dict = {
    1:"value1",
    10.2:"value1",
    "key3":"value1",
    "key4":"value1"
}
print(My_dict)

Biodata = {
    "Name":"Sumanjali",
    "Roll.No":"D0",
    "Branch":"CSE AIML",
    "Place":"Miyapur"
}
print(Biodata)
#Dictionary using constructer:
Biodata1 = dict(Name = "Sumanjali",Roll_No = "D0",Branch = "CSE AIML",Place = "Miyapur")
print(Biodata1)

#Empty dictionary:
E_D= {}
print(E_D)

#Accessing the Dictionary:
Biodata = {
    "Name":"Sumanjali",
    "Roll.No":"D0",
    "Branch":"CSE AIML",
    "Place":"Miyapur"
}
#square brackets:
print(Biodata["Name"])
print(Biodata["Roll.No"])
print(Biodata["Branch"])
print(Biodata["Place"])

#using get() method:
print(Biodata.get("Name"))
print(Biodata.get("Roll.No"))
print(Biodata.get("Branch"))
print(Biodata.get("Place"))

#Adding and Updating dictionary:
Biodata = {
    "Name":"Sumanjali",
    "Roll.No":"D0",
    "Branch":"CSE AIML",
    "Place":"Miyapur"
}
Biodata["Age"]= 18
print(Biodata)
Biodata["Place"]="Hyderabad"
print(Biodata)

#Removing in Dictionary:
Biodata = {
    "Name":"SaiRam",
    "Roll.No":"F9",
    "Branch":"CSE AIML",
    "Place":"Hyderabad",
    "Role":"Charminar Model"
}
#pop():Removes the key values
Biodata.pop("Roll.No")
print(Biodata)
#popitem():
Biodata.popitem()
print(Biodata)
#del(delete):
del Biodata["Branch"]
print(Biodata)
#Clear:
Biodata.clear()
print(Biodata)

# Dictionary Methods:
Biodata = {
    "Name":"Sumanjali",
    "Roll.No":"D0",
    "Branch":"CSE AIML",
    "Place":"Miyapur",
    "Role":"Software Developer"
}
print(Biodata.keys()) #dict_keys(['Name', 'Roll.No', 'Branch', 'Place', 'Role'])
print(Biodata.values()) #dict_values(['Sumanjali', 'D0', 'CSE AIML', 'Miyapur', 'Software Developer'])
print(Biodata.items()) #dict_items([('Name', 'Sumanjali'), ('Roll.No', 'D0'), ('Branch', 'CSE AIML'), ('Place', 'Miyapur'), ('Role', 'Software Developer')])

#Updating update():
Biodata.update({"Role":"Web Developer","Place":"Hyderabad"})
print(Biodata)

#Loops for Dictionary:
L = [10,20,30,40,50]
for i in range(0,5):
    print(L[i])
for i in L:
    print(i)
    
Biodata = {
    "Name":"Sumanjali",
    "Roll.No":"D0",
    "Branch":"CSE AIML",
    "Place":"Miyapur",
    "Role":"Software Developer"
}  

for i in Biodata:
    print(i)
for i in Biodata.keys():
    print(i)
for i in Biodata.values():
    print(i)
for i  in Biodata.items():
    print(i)
    
#Nested Tuple:
T = (10,(20,30),(40,50))
#i=   0   1         2
print(T[2][1])

#Nested Dictionary:
Students = {
    "S1":{"Name":"Nandhan","Roll.No":"L6"},
    "S2":{"Name":"Anurag","Roll.No":"L7"},
    "S3":{"Name":"Mani","Roll.No":"L8"}
} 
print(Students["S1"]["Name"]) #Nandhan
print(Students["S2"]["Name"]) #Anurag
print(Students["S3"]["Name"]) #Mani
print(Students["S1"]["Roll.No"]) #L6
print(Students["S2"]["Roll.No"]) #L7
print(Students["S3"]["Roll.No"]) #L8