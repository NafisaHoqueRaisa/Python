# Different ways to write strings

Text1 ="Hi"
Text2 ='Hello'
Text3 ="""How are you"""

print("Text1 =",Text1)
print("Text2 =",Text2)
print("Text3 =",Text3)


# New line string using \n

str = "My name is Raisa \n From Bangladesh \n Want to go abroad"
print(str)

# Length of a string

str = "What's going on"
print("Length of this string =",len(str))

#  Find specific character using index

Text = "what the hell is going on"
Result = Text[9]
print("Character at index 9 =", Result)


# Slice string (start to end)

str = "My name is Raisa"
print("First 5 characters =",str[0:5])

str = "My name is Raisa"
print("last 5 characters =",str[-6:-1])


# String methods

str = "i am so so angry"
print("Ends with angry.....(?) =",str.endswith("angry"))
print("Ends with happy.....(?) =",str.endswith("happy"))
print("Capitalize =",str.capitalize())
print("Replace 'am' with 'was' =",str.replace("am","was"))
print("Index of angry =",str.find("angry"))
print("Count of so =",str.count("so"))


# Basic if–else

x = 10
if x > 8:
 print("x is greater than 10")

else:
 print("Nothing")


#  if – elif – else

Trafficsignal = "Red"

if Trafficsignal == "Red":
      print("Stop the car")

elif Trafficsignal == "Green":
      print("Start the car")

elif Trafficsignal == "Yellow":
      print("Slow the car")

else:
      print("Invalid")



# AND / OR / NOT Operators

x = 15
y = 10

# AND
if x > 10 and y < 15:
    print("Both conditions are True")

# OR
if x > 5 or y > 10:
    print("At least one condition is True")

# NOT
if not(x > 15):
    print("x is equal 15")

# Short form (Ternary) if–else

x = 21
print("x is odd") if x % 2 != 0 else  print("x is even")

x = 20
print("x is even") if x % 2 == 0 else  print("x is odd")

# in or not in operator

Name = ["Raisa","Nafisa","Hoque"]

if "Raisa" in Name:
    print("Raisa is in the list")
if "Rasiar" not in Name:
    print("Not in the list")