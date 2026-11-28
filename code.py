""" """ """ name = "Disha Das"
print("Hello World!", name)
my_variable = 10 
print("My variable is:", my_variable)
age = 20
print("My age is:", age)
print(type(name)) #string
print(type(my_variable))
print(type(age)) #int
cgpa=9.5
print(type(cgpa)) #float
isStudent=True
print(type(isStudent))


#user input
input_name = input("Enter your name: ")
print("Hello", input_name)
print("Hello" + " " + input_name) #with space concatenation

#exercise
first_name=input("Enter your first name: ")
last_name=input("Enter your last name: ")
name=first_name + " " + last_name
age=int(input("Enter your age: "))
height=float(input("Enter your height: "))
print(age)
print(height)
print(name)

age=input("Enter your age: ")
print(age)
print(type(age)) # string as input() function always returns string
#print(age+1) #error as age is string and cannot be added to int so we need to convert it to int called typecasting
age=int(age) + 1 #typecasting
print(type(age)) # int after typecasting
print(age)  
print(float(age)) #typecasting to float


#type conversion (implicit) vs typecasting (explicit)
#type conversion is automatic conversion of one data type to another data type by python interpreter
#typecasting is manual conversion of one data type to another data type by the user
print(1+1.5) #type conversion as 1 is int and 1.5 is float so python automatically converts 1 to float and then adds them
print(1+int(1.5)) #typecasting as we are manually converting 1.5 to int and then adding them


a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
sum=a+b
print("The sum of", a, "and", b, "is:", sum)




#string operations
name="Disha Das"
grade='A'

print(name.upper()) #upper case
print(name.lower()) #lower case
print(name.capitalize()) #first letter uppercase
print(name.title()) #title case. the output will be "Disha Das" as the first letter of each word is capitalized
#if i want to comment out a block of code i can use triple quotes or ctrl + / to comment out a block of code  """

#find
""" name="Disha Das"
print(name.find("Das")) #finds the index of the first occurrence of the substring "Das" in the string "Disha Das"
print(name.find("k")) #returns -1 as "k" is not present in the string "Disha Das"   

#replace
print(name.replace("Das", "D")) #replaces the substring "Das" with "D" in the string "Disha Das"    


#check for presence of substring
print("Das" in name) #returns True as "Das" is present in the string "Disha Das"
print("k" in name) """ #returns False as "k" is not present in the string "Disha Das"
# in is a keyword in python which is used to check for the presence of a substring in a string. It returns True if the substring is present and False if it is not present.
# keywords are reserved words in python which have special meaning and cannot be used as variable names. Some examples of keywords are: if, else, for, while, break, continue, pass, def, return, import, from, as, class, try, except, finally, raise, with, lambda, yield, global, nonlocal, assert, del, and, or, not, is, in.

#exercise 2 
""" product_1price=float(input("Enter the price of product 1: "))
product_2price=float(input("Enter the price of product 2: "))
product_3price=float(input("Enter the price of product 3: "))
total_bill_amount=product_1price + product_2price + product_3price
print("The total bill amount is:", total_bill_amount)
avg_bill_amount=total_bill_amount/3
print("The average bill amount is:", avg_bill_amount) """
name=("Disha Das")
print("Z" in name) #returns True as "Z" is present in the string "Disha Das"
