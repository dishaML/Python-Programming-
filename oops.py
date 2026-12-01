#Object Oriented Programming
""" To map code to real-world scenarios, we use objects. Programming with objects
is called object oriented programming (OOP).
For example, every student has a name and marks, and can do things like
calculate an average. OOP lets us bundle that data and those actions together. """

#Class and Object
""" A class is a blueprint for creating objects.
An object (instance) is a real thing made from that blueprint. """


# creating class
class Student:
    name = "karan kumar"


# creating object (instance/ instances of class)
s1 = Student()
print(s1.name)

s2 = Student()
print(s2.name) 

""" Output:
karan kumar
karan kumar
 """

class Car: #class name
    color = "red" #class attribute
    model = "BMW" #class attribute
    
car1 = Car() #object instantiation
print(car1.color) #red
print(car1.model) #BMW


#Class and Instance Attributes
""" 
Class attribute (Class.attr): shared by all objects of the class. e.g college_name is a class attribute of the Student class. All Student objects will have the same college_name.
Instance attribute (obj.attr): belongs to one particular object. e.g. name, age, etc. are instance attributes of a Student object.

 """


class Student:
   college_name = "ABC College"   #class attribute
   name = "Anonymous"  #class attribute
def __init__(self, name): #this is a constructor method that initializes the instance attribute 'name' when a new object of the Student class is created
    self.name = name  #instance/objattribute....always obj attr > class attr

s1 = Student("John") #self.name is set to "John" for this instance
s2 = Student("Jane") #self.name is set to "Jane" for this instance

print(s1.name, s2.name)
print(Student.college_name)
print(s1.college_name)

#If an object has an instance attribute with the same name as a class attribute, the instance attribute is used for that object


#__init__ Function (Constructor)

All classes have a function called 
__init__() , which is always executed when an object is created. It is used to give initial values to the object.

# creating class
class Student:
    def __init__(self, fullname):
        self.name = fullname

# creating object
s1 = Student("karan")
print(s1.name)


""" Output:
karan 

self is a reference to the current object. It is used to access the variables that
belong to that object. Python passes it automatically, so we don't write it when
creating the object.
that is why we have to use self when we want to refer to instance attributes and methods from within the class.
means simply self is a reference to the current instance of the class, and it is used to access variables and methods associated with that instance.
self is the object itself. It is a way for the object to refer to itself, and it allows us to access the attributes and methods of the object from within the class.


#default constructor vs parameterized constructor is that default constructor does not take any parameters, while parameterized constructor takes one or more parameters to initialize the object with specific values.

"""
#class is a collection of data(attributes/properties) and methods (functions) that operate on that data. It is a blueprint for creating objects. An object is an instance of a class, which means it is a specific realization of the class with its own unique data and behavior.
# Methods are functions that belong to objects. Their first parameter is self 

class Student:
    #parameterized constructor
    def __init__(self, fullname):
        self.name = fullname

    #default constructor
    def hello(self):
        print("hello", self.name)

s1 = Student("karan")
s1.hello() 


#output:
#hello karan


#Create a Student class that takes name and marks of 3
subjects as arguments in the constructor. Then create a
method to print the average
