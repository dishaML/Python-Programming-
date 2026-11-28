#data types is of two types 1. primitive (int,bool,float,str) 2. complex(list,tuple,set,dictionary)
 
#list is mutable
marks=[34,66,77,33,56,90.5, 'A'] # WE CAN STORE MULTIPLE TYPES OF DATA IN A LIST
print(marks, type(marks))

#LENGTH
print(len(marks))

#index
# print(marks[0]) # first index
print(marks[-1])# last index

#slicing a list
print(marks[0:3]) #index 0,1,2
print(marks[-3:-1])
print(marks[:]) #whole list
print(marks[:2]) # index 0,1
print(marks[3:]) # index 3,4,5,6


#loop in list
marks=[12,34,45,56,77,23]

for score in marks:
    print(score) #prints the whole list one by one

marks.append(46)
print(marks)

marks.insert(0,33)#0th position inserting 33
print(marks)
marks.insert(1,93)
print(marks)

print(34 in marks)# gives T OR F

marks.clear()
print(marks,len(marks))#empty list
