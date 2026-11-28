#functions
#user defined functions 

""" price1=100
new_price1= price1+(new_price1*0.18)
print(new_price1) """

#same price2 , price3,..... will come so redundancy gets increased thats why we use functions
 
 # 2 nums sum

def sum(a,b): #func define, a and b are parameters
    print(a+b)

(sum(1,2)) #func call(use) 1 and 2 are arguments

def calc_gst(price):
    new_price = price+ price * 0.18 
    print(new_price) #return new_price

calc_gst(100)
calc_gst(2050)

#in-built function

print("Hello")
print(len(1,2,3,4,5))
print(min(1,2,3,4,5))
print(max(1,3,3,4,6))

#module functions
import math
print(random.random()) #0 to 1
print(random.randint(1,10))#a,b
print(dir(math))



#WAF to count the number of vowels in a string
def count_vowels(string):
    count = 0
    for ch in string:
        if ch.lower() in "aeiou":
            count += 1
    return count

s = input("Enter a string: ")
print("Number of vowels:", count_vowels(s))



#WAF to return the average marks if a list of marks is passed as a parameter
def average(marks):
    total = sum(marks)
    avg = total / len(marks)
    return avg

marks = [80, 75, 90, 85, 70]
print("Average marks:", average(marks))