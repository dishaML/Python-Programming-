""" 2+2 # 2 is operand and + is operator. 2+2 is an expression which evaluates to 4. 4 is the result of the expression.
print(2+2) # 4


#operator precedence
# the precedence of all the operators in python is as follows:
# 1. Parentheses ()
# 2. Exponentiation (**)
# 3. Multiplication (*), Division (/), Floor Division (//), Modulus (%) these four operators have the same precedence and are evaluated from left to right
# 4. Addition (+), Subtraction (-) these two operators have the same precedence and are evaluated from left to right

#operator precedence is the order in which the operators are evaluated in an expression. For example,
print(2 + 3 * 4) # multiplication is performed before addition, so the result is 14
print((2 + 3) * 4) # parentheses override the default precedence, so the result is 20



#arithmetic operators
print(2+2) # addition
print(2-2) # subtraction
print(2*2) # multiplication
print(2/2) # division
print(2//2) # floor division gives the quotient of the division and discards the decimal part. For example, 5//2=2 and 5/2=2.5
print(2%2) # modulus gives the remainder of the division. For example, 5%2=1 and 5/2=2.5
print(2**2) # exponentiation gives the result of raising the first operand to the power of the second operand. For example, 2**3=8 and 3**2=9

#assignment operators
x=5 # assignment operator assigns the value of the right operand to the left operand. For example, x=5 assigns the value 5 to the variable x.
x+=5 # x=x+5 is equivalent to x+=5. It adds the value of the right operand to the left operand and assigns the result to the left operand. For example, if x=5, then x+=5 will make x=10.
x-=5 # x=x-5 is equivalent to x-=5. It subtracts the value of the right operand from the left operand and assigns the result to the left operand. For example, if x=10, then x-=5 will make x=5.
x*=5 # x=x*5 is equivalent to x*=5. It multiplies the value of the right operand with the left operand and assigns the result to the left operand. For example, if x=5, then x*=5 will make x=25.
x/=5 # x=x/5 is equivalent to x/=5. It divides the value of the left operand by the right operand and assigns the result to the left operand. For example, if x=25, then x/=5 will make x=5.
x//=5 # x=x//5 is equivalent to x//=5. It divides the value of the left operand by the right operand and assigns the quotient to the left operand. For example, if x=5, then x//=5 will make x=1.
x%=5 # x=x%5 is equivalent to x%=5. It calculates the remainder of the division of the left operand by the right operand and assigns the result to the left operand. For example, if x=5, then x%=5 will make x=0.
x**=5 # x=x**5 is equivalent to x**=5. It raises the left operand to the power of the right operand and assigns the result to the left operand. For example, if x=2, then x**=5 will make x=32.



#comparison operators or relational operators are used to compare two values and return a boolean value (True or False) based on the comparison. The comparison operators in python are:
x=5
print(x == 5) # equality operator checks if the values of two operands are equal. For example, x == 5 will return True if x is 5.
print(x != 5) # inequality operator checks if the values of two operands are not equal. For example, x != 5 will return True if x is not 5.
print(x < 5) # less than operator checks if the value of the left operand is less than the value of the right operand. For example, x < 5 will return True if x is less than 5.
print(x > 5) # greater than operator checks if the value of the left operand is greater than the value of the right operand. For example, x > 5 will return True if x is greater than 5.
print(x >= 5) # greater than or equal to operator checks if the value of the left operand is greater than or equal to the value of the right operand. For example, x >= 5 will return True if x is greater than or equal to 5.
print(x <= 5) # less than or equal to operator checks if the value of the left operand is less than or equal to the value of the right operand. For example, x <= 5 will return True if x is less than or equal to 5.



#logical operators
#logical operators are used to combine multiple conditions and return a boolean value (True or False) based on the combination. The logical operators in python are:
# and: returns True if both conditions are True
# or: returns True if at least one of the conditions is True
# not: returns True if the condition is False and vice versa

print(not True) # returns False as the condition is True
print(not False) # returns True as the condition is False
print(not(3>2 and 2>1))  """# returns False as both conditions are True




""" ##identity operators
#identity operators are used to compare the memory location of two objects and return a boolean value (
True or False) based on the comparison. The identity operators in python are:
# is: returns True if both objects have the same memory location
# is not: returns True if both objects have different memory locations
x=5
y=5
print(x is y) # returns True as both x and y have the same memory location
x=5
y=10
print(x is not y) """ # returns True as both x and y have different memory locations



#membership operators
#membership operators are used to check if a value is present in a sequence (list, tuple, string, etc.) and return a boolean value (True or False) based on the check. The membership operators in python are:
# in: returns True if the value is present in the sequence
# not in: returns True if the value is not present in the sequence
""" 3 in [1, 2, 3, 4, 5] # returns True as 3 is present in the list [1, 2, 3, 4, 5]
print(3 not in [1, 2, 3, 4, 5])  """# returns False as 3 is present in the list [1, 2, 3, 4, 5]




#bitwise operators
#bitwise operators are used to perform bit-level operations on binary numbers. The bitwise operators in python are:
# &: bitwise AND operator performs a logical AND operation on each pair of corresponding bits of two        
# |: bitwise OR operator performs a logical OR operation on each pair of corresponding bits of two        
# ^: bitwise XOR operator performs a logical XOR operation on each pair of corresponding bits of two        
# ~: bitwise NOT operator performs a logical NOT operation on each bit of a number        
# <<: left shift operator shifts the bits of a number to the left by a specified number of positions        
# >>: right shift operator shifts the bits of a number to the right by a specified number of positions        


#conditional statements
#conditional statements are used to perform different actions based on different conditions. The conditional statements in python are:
# if: executes a block of code if the condition is True 
# else: executes a block of code if the condition is False
# elif: executes a block of code if the previous condition is False and the current condition is True

#conditional operators are also known as ternary operators as they take three operands. The syntax of the conditional operator is:
# value_if_true if condition else value_if_false


""" #program 1
age=int(input("Enter your age: "))
if age>=18:
    print("You are eligible to vote.") #indentation of 4 spaces is used to indicate that the print statement is part of the if block. If the condition is True, the print statement will be executed. If the condition is False, the print statement will be skipped and the program will continue to the next line of code.
else:
    print("You are not eligible to vote.")

print("end of program") #this line will be executed regardless of the condition as it is not part of the if block. It is outside the if block and will be executed after the if block is completed.


#program 2
if age>=18:
    print("You are eligible to vote.")
elif age>=16:
    print("You are eligible to apply for a driving license.")
elif age>=14:
    print("You are eligible to apply for a learner's license.")
else:
    print("You are not eligible to vote or apply for a driving license or learner's license.")



#program 3
marks=int(input("Enter your marks: "))
if 80 <= marks <= 100:  #marks>=80 and marks<=100
    print("You have scored A grade.")
elif 60 <= marks < 80:  #marks>=60 and marks<80
    print("You have scored B grade.")
elif 40 <= marks < 60:  #marks>=40 and marks<60 # else: could also be used here instead of elif as it is the last condition and if all the previous conditions are False, this condition will be True. But using elif is a good practice as it makes the code more readable and understandable.
    print("You have scored C grade.")



#mini project 1
#building a simple calculator that can perform all arithmetic operations (+, -, *, /, //, %, **) based on user input. The calculator will take two numbers and an operator as input from the user and perform the corresponding operation. The calculator will also handle invalid operator input and division by zero errors.

num1=float(input("Enter the first number: "))
num2=float(input("Enter the second number: "))
operator=input("Enter the operator (+, -, *, /, //, %, **): ")

if operator == "+":
    result = num1 + num2
    print(f"The result of {num1} + {num2} is {result}")
elif operator == "-":
    result = num1 - num2
    print(f"The result of {num1} - {num2} is {result}")
elif operator == "*":
    result = num1 * num2
    print(f"The result of {num1} * {num2} is {result}")
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is {result}")
    else:
        print("Error: Division by zero is not allowed.")
elif operator == "//":
    if num2 != 0:
        result = num1 // num2
        print(f"The result of {num1} // {num2} is {result}")
    else:
        print("Error: Division by zero is not allowed.")
elif operator == "%":
    if num2 != 0:
        result = num1 % num2
        print(f"The result of {num1} % {num2} is {result}")
    else:
        print("Error: Division by zero is not allowed.")
elif operator == "**":
    result = num1 ** num2
    print(f"The result of {num1} ** {num2} is {result}")
else:
    print("Error: Invalid operator entered.") """


#or

a=float(input("Enter a number: "))
b=float(input("Enter another number: "))
op=input("Enter the operator (+, -, *, /, //, %, **): ")
if op=="+":
    print(a+b)
elif op=="-":
    print(a-b)
elif op=="*":
    print(a*b)
elif op=="/":
    print(a/b)
elif op=="//":
    print(a//b)
elif op=="%":
    print(a%b)
elif op=="**":
    print(a**b)
else:
    print("Error: Invalid operator entered.") # like && will give error as it is not a valid operator in python. Only the operators mentioned above are valid in python.


