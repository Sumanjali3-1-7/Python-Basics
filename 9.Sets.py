                  #SETS#
#Unique vales only:
a = {1,1,2,2,3,3,2,2,1,1,3,3}
print(a)
print(type(a))

#Empty set
s1 = {}
print(s1)
print(type(s1))# dictionary
s2 = set()
print(s2)
print(type(s2))

#Accessing sets:
A = {"Rajinikanth","Snake king","Upendra"}
for role in A:
    print(role)
    
#Adding an element in sets:
S = {12,18,20}
S.add(25)# adds only single element in any position
S.update([34,29])#adds the multiple values in the set
print(S) #{34, 12, 18, 20, 25, 29}

#Deleting the elements in set:
#remove():
S.remove(25) 
print(S) #{34, 12, 18, 20, 29}
#discard():
S = {34, 12, 18, 20,25, 29,25}
S.discard(26)
print(S) #{34, 18, 20, 25, 12, 29}
# #pop():
S = {12,18,20,25,34,29,25}
S.pop()
print(S)
#clear():
S = {12,18,20,25,34,29,25}
S.clear()
print(S)

# Mathematical Operators in Set:
#Union "U" = "|" :
A = {1,2,3}
B = {4,5,6}
print(A|B) #{1, 2, 3, 4, 5, 6}
#Intersection "n" = "&" :
A = {1,2,3,4}
B = {3,4,5,6}
print(A&B) #{3, 4}
#Difference "-" = "-"
A = {1,2,3,4}
B = {3,4,5,6}
print(A-B) #{1, 2}
print(B-A) #{5, 6}
#Symmetric Difference = "^" :
A = {1,2,3,4}
B = {3,4,5,6}
print(A^B) #{1, 2, 5, 6}

#Mathematical operations using functions:
A = {1,2,3,4}
B = {3,4,5,6}
#Union 
print(A.union(B)) #{1, 2, 3, 4, 5, 6}
#Intersection
print(A.intersection(B)) #{3, 4}
#Difference
print(A.difference(B)) #{1, 2}
#Symmetric Difference
print(A.symmetric_difference(B)) #{1, 2, 5, 6}

#len():
S = {10,15,82,96,22}
print(len(S)) #5
#max():
S = {10,15,82,96,22}
print(max(S)) #96
#min():
S = {10,15,82,96,22}
print(min(S)) #10
#sum():
S = {10,15,82,96,22}
print(sum(S)) #225
