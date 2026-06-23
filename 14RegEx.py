import re 


#A RegEx, or Regular Expression, 
# is a sequence of characters that forms a search pattern.
#RegEx can be used to check if a string contains the specified search pattern.

#Python has a built-in package called re,
#  which can be used to work with Regular Expressions.
#Import the re module:



#Check if the string starts with "The" and ends with "Spain":

txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)

if x:
  print("YES! We have a match!")
else:
  print("No match")


#RegEx Functions

#The re module offers a set of functions that 
# allows us to search a string for a match:
#Function 	Description
#findall 	Returns a list containing all matches
#search 	Returns a Match object if there is a match anywhere in the string
#split 	Returns a list where the string has been split at each match
#sub 	Replaces one or many matches with a string

#findall
#Return a list containing every occurrence of "ai":

txt = "The rain in Spain"
x = re.findall("ai", txt)
print(x)


txt2 = "The rain in Spain"
x2 = re.findall("Portugal", txt2)
print(x2) 

#search

txt3 = "The rain in Spain"
x3 = re.search("\s", txt3)

print("The first white-space character is located in position:", x3.start()) 


#none

txt4 = "The rain in Spain"
x4 = re.search("Portugal", txt4)
print(x4) 

#spilt
txt5 = "The rain in Spain"
x5 = re.split("\s", txt5)
print(x5) 


#maxspilt
txt6 = "The rain in Spain"
x6 = re.split("\s", txt6, 1)
print(x6) 

#Sub
txt7 = "The rain in Spain"
x7 = re.sub("\s", "9", txt7)
print(x7) 

#Match Object

#A Match Object is an object containing 
# information about the search and the result.

#Note: If there is no match, the value None 
# will be returned, instead of the Match Object.

#The search() function returns a Match object:

txt8 = "The rain in Spain"
x8 = re.search("ai", txt8)
print(x8)

#The Match object has properties and methods used to retrieve
# information about the search, and the result:

#.span() returns a tuple containing the start-, and end positions of the match.
#.string returns the string passed into the function
#.group() returns the part of the string where there was a match

txt9 = "The rain in Spain"
x9 = re.search(r"\bS\w+", txt9)
print(x9.span()) 

txt10 = "The rain in Spain"
x10 = re.search(r"\bS\w+", txt10)
print(x10.string) 

txt11 = "The rain in Spain"
x11 = re.search(r"\bS\w+", txt11)
print(x11.group()) 
