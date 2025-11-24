# Basic Function
def hi():
    print("Hi, bye")

hi()


#  Function with Parameter

def self(name):
    print(f"Hi, {name}!")

self("Raisa")



#  Function with Return Value

def add(x, y):
    return x + y

result = add(5, 3)
print(result)






# normal Factorial 
n = 5
fact = 1
for i in range(1 , n+1):
    fact*=i

print(fact) 


# using Funcation 

def factorial(n):
    fact = 1 
    for i in range(1, n+1):
        fact*=i 
    print(fact)

factorial(6)
