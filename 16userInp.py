#Python allows for user input.

#That means we are able to ask the user for input.

#The following example asks for your name,
#  and when you enter a name, it gets printed on the screen:
print("Enter your name:")
name = input()
print(f"Hello {name}")


#Using prompt

#In the example above, the user had to input their name on
#a new line. The Python input() function has a prompt parameter, 
#which acts as a message you can put in front of the user input, 
# on the same line:
name2 = input("Enter your name:")
print(f"Hello {name2}")


name3 = input("Enter your name:")
print(f"Hello {name3}")
fav1 = input("What is your favorite animal:")
fav2 = input("What is your favorite color:")
fav3 = input("What is your favorite number:")
print(f"Do you want a {fav2} {fav1} with {fav3} legs?")


x = input("Enter a number:")

#find the square root of the number:
y = math.sqrt(float(x))

print(f"The square root of {x} is {y}")

#Validate Input
y = True
while y == True:
  x = input("Enter a number:")
  try:
    x = float(x);
    y = False
  except:
    print("Wrong input, please try again.")

print("Thank you!") 

