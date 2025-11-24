# Looping through list 

Names = ["Raisa","Nafisa","Asiar"]

for Name in Names:
   print(Name)


# Looping through string

for letter in "Raisa":
    print(letter)


# range(START, END, STEP)

for i in range(1,20,2):
    print(i)


# Nested Loop

   # we will get 0,1,2 for four times
for i in range(4):

    # we will get 0,1,2
    for j in range(3):  
        print(j)



# break statement
for i in range(10):
    if i == 6:
        break
    print(i)


# continue statement
for i in range(10):
    if i == 6:
        continue
    print(i)



# Sum of list numbers
numbers = [1, 2, 3, 4, 5]
total = 0

for num in numbers:
    total += num

print("Total:", total)
