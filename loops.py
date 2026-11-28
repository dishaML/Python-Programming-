#range 


""" 
nums=range(10) # 10 is exclusive so it will return numbers from 0 to 9
print(nums) # returns a range object that represents the sequence of numbers from 0 to 9. The range object can be converted to a list or tuple using the list() or tuple() functions, respectively.

range(10) # returns a range object that represents the sequence of numbers from 0 to 9. The range object can be converted to a list or tuple using the list() or tuple() functions, respectively.
print(list(range(10))) # returns a list of numbers from 0 to 9
#range(n) # returns a range object that represents the sequence of numbers from 0 to n-1.


range(start=0, stop=10, step=1) # returns a range object that represents the sequence of numbers from start to stop-1 with a step of step. The range object can be converted to a list or tuple using the list() or tuple() functions, respectively.
print(list(range(start=0, stop=10, step=1))) """ # returns a list of numbers from 0 to 9 with a step of 1


#WHILE LOOP
i = 0
while i < 10:
    print(i)
    i += 1 # i = i + 1


counter = 0
while counter <= 5:
    print("Disha Das")
    counter += 1 # counter = counter + 1


counter = 0
while counter < 5: # infinite loop as counter is always less than 5 so it will keep printing "Disha Das" infinitely we can stop the loop by pressing ctrl+c
    print("Disha Das")
    counter += 1 # counter = counter + 1


i=1
while i<=5:
    print(i)
    i+=1 # i = i + 1 #if this line is not present then it will be an infinite loop as i will always be 1 and the condition will always be true so it will keep printing 1 infinitely we can stop the loop by pressing ctrl+c


i=1
while i<=5:
    print(i * "*") # prints * i times so for i=1 it will print *, for i=2 it will print **, for i=3 it will print ***, for i=4 it will print ****, for i=5 it will print *****
    i+=1 # i = i + 1 #if this line is not present then it will be an infinite loop as i will always be 1 and the condition will always be true so it will keep printing * infinitely we can stop the loop by pressing ctrl+c


i=5
while i>=1:
    print(i * "*") # prints * i times so for i=5 it will print *****, for i=4 it will print ****, for i=3 it will print ***, for i=2 it will print **, for i=1 it will print *
    i-=1 # i = i - 1 #if this line is not present then it will be an infinite loop as i will always be 5 and the condition will always be true so it will keep printing ***** infinitely we can stop the loop by pressing ctrl+c




#FOR LOOP
for i in range(5):
    print(i) # prints numbers from 0 to 4 as range(5) returns a range object that represents the sequence of numbers from 0 to 4


for i in range(1,6):
    print(i) # prints numbers from 1 to 5 as range(1,6) returns a range object that represents the sequence of numbers from 1 to 5


#print 1-10 all the even numbers using for loop

for i in range(1,11):
    if i%2==0:
        print(i) # prints all the even numbers from 1 to 10


for i in range(2,11,2):
    print(i) # prints all the even numbers from 2 to 10 with a step of 2    



#multiples of 3 [1 to 50]
for i in range(1,51):
    if (i==21):
        break # breaks the loop when i is 21 so it will print all the multiples of 3 from 1 to 20
    if i%3==0:
        print(i) # prints all the multiples of 3 from 3 to 50 with a step of 3  

print("outside the loop") # this line will be executed after the loop is broken



for i in range(1,51):
    if (i==21):
        continue # skips the iteration when i is 21 so it will print all the multiples of 3 from 1 to 50 except 21
    if i%3==0:  
        print(i) # prints all the multiples of 3 from 3 to 50 with a step of 3 except 21

print("outside the loop")


#PRINT ALL THE PRIME NUMBERS FROM 1 TO 100
for num in range(1,101):    
    if num > 1: # prime numbers are greater than 1
        for i in range(2,num): # check for factors from 2 to num-1
            if (num % i) == 0: # if num is divisible by i then it is not prime
                break # break the loop if num is not prime
        else: # if the loop is not broken then num is prime
            print(num) # print the prime numbers from 1 to 100  

#print all odd numbers from 1 to 21
for i in range(1,22):
    if i%2!=0:
        print(i) # prints all the odd numbers from 1 to 21  


#print the table of 51
for i in range(1,11):
    print("51 x", i, "=", 51*i) # prints the table of 51 from 1 to 10


#print all multiples of 3 from 1 to 50 but skip 15
for i in range(1,51):
  if i%3==0:
    print(i)
  if i==15:
    continue

#take two integers a and b as input.Find and print the first number between 1 and 1000 that is divisible by both numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

for i in range(1, 1001):
    if i % a == 0 and i % b == 0:
        print("First common divisible number is:", i)
        break
else:
    print("No common number found between 1 and 1000")