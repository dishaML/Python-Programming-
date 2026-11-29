#Recursion is when a function calls itself repeatedly. Every recursive functionneeds a base case: a condition where it stops calling itself. Without it, the function would run forever (and Python stops it with a RecursionError ).

#Print n to 1 backwards:
def show(n):
    if n == 0:   #  base case     
        return
    print(n)
    show(n - 1)      # function calls itself  
    print("END")
show(5)


# call stack: 
# Factorial using Recursion, recurrence relation
# n! = n × (n−1)!, and 0! = 1!= 1 (base case).

def fact(n):
    if n == 0 or n == 1:   #base case where recursion stops  
        return 1
    else:
        return n * fact(n - 1)
print(fact(5))




#Write a recursive function to calculate the sum of the first n natural numbers.
def calc_sum(n):
    if n == 0:            #base case        
        return 0
    return n + calc_sum(n - 1)
print(calc_sum(5))




#Write a recursive function to print all elements in a list. Hint: use the list and an index as parameters.
def print_list(items, idx=0):
    if idx == len(items):       # base case: reached the end  
            return
    print(items[idx])
    print_list(items, idx + 1)
print_list(["mango", "apple", "banana"])