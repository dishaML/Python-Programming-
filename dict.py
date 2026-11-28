#dictionary- mutable {key:value} keys are all unique, values can be duplicate
 #mutable data types are slower

marks={"Maths":55,"physics":57,"chemistry":67}
print(marks,type(marks))

print(marks["physics"])
#modify
marks["physics"]=99
print(marks["physics"])

marks["english"]=68
print(marks["english"])

for key in marks:
    print(key, marks[key])



"""question
Given a list of roll numbers: [101, 105, 102, 101, 108, 105, 110). Print all unique roll nums in the list.
Given Employee records in the form of a list of tuples where each tuple contains:
(Employee ID, Employee Name, Salary)
Example - [
(101, "Alice", 50000),
(102, "Bob", 65000),
(103, "Charlie", 45000)
]
Ask user to enter Employee ID & search it inside records. """


# Question 1: Print all unique roll numbers from the list

roll_numbers = [101, 105, 102, 101, 108, 105, 110]

unique_roll_numbers = set(roll_numbers)

print("Unique roll numbers:", unique_roll_numbers)


# Question 2: Search for an Employee using Employee ID

employees = [
    (101, "Alice", 50000),
    (102, "Bob", 65000),
    (103, "Charlie", 45000)
]

employee_id = int(input("Enter Employee ID to search: "))

found = False

for employee in employees:
    if employee[0] == employee_id:
        print("Employee Found!")
        print("Employee ID:", employee[0])
        print("Employee Name:", employee[1])
        print("Employee Salary:", employee[2])
        found = True
        break

if not found:
    print("Employee not found!")


    