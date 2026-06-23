class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

#Use the Person class to create an object,
# and then execute the printname method:

x = Person("John", "Doe")
x.printname()


#Create a Child Class
#To create a class that inherits the functionality from another class,
#  send the parent class as a parameter when creating the child class:
class Student(Person):
  pass
#Note: Use the pass keyword when you do not want
#  to add any other properties or methods to the class.

class Student2(Person):
  pass

x2 = Student2("Mike", "Olsen")
x2.printname()


#We want to add the __init__() 
# function to the child class (instead of the pass keyword).
#Note: The __init__() function is called 
#automatically every time the class is being used to create a new object.
class Student3(Person):
  def __init__(self, fname, lname):
    #add properties
    self.fname= fname
    self.lname= lname

#When you add the __init__() function,
#  the child class will no longer
#  inherit the parent's __init__() function.

#Note: The child's __init__() function 
# overrides the inheritance of the parent's __init__() function.

#To keep the inheritance of 
#the parent's __init__() function, add a call to the parent's __init__() function:
class Student4(Person):
  def __init__(self, fname, lname):
    Person.__init__(self, fname, lname)

x4 = Student4("Mike4", "Olsen4")
x4.printname()


#Use the super() Function

#Python also has a super() function
#that will make the child class inherit
#  all the methods and properties from its parent:

class Student5(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)

x5 = Student5("Mike5", "Olsen5")
x5.printname()

#by using the super() function,
#  you do not have to use the name of the parent element,
#it will automatically inherit the methods and properties from its parent.

#Add Properties

class Student6(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)
    self.graduationyear = 2019

x6 = Student6("Mike6", "Olsen6")
# print("der Stundent mike 6 ist im" + x.graduationyear +"fertig geworden")
print(x6.graduationyear)


#Add a year parameter, and pass the correct year when creating objects:

class Student7(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

x7 = Student7("Mike7", "Olsen7", 2019)
print(x7.graduationyear)


#Add Methods
class Person2:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person2):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

  def welcome(self):
    print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)

x = Student("Mike", "Olsen", 2024)
x.welcome()
