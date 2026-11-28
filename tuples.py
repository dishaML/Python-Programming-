# tuples are immutable
marks=(33,44,45,66,77,22,22)
print(marks, type(marks))
print(marks[4])


print(marks.count(22))
print(marks.index(66))
#marks[0]=100 #item assignment is not possible for tuples
print(type(marks))

