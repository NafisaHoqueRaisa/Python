# delete an attribute

class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

s1 = student("Raisa",90) 
del s1.name

# WANT to delete the attribute and check safely, use hasattr():
  
if hasattr(s1, "name"):
    print(s1.name)
else:
    print("Name attribute does not exist anymore")





class Authentication:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass  # private attribute

    # Getter method to access password safely
    def get_password(self):
        return self.__acc_pass

    # Optional: method to reset password
    def reset_password(self, new_pass):
        self.__acc_pass = new_pass
        print("Password updated successfully.")

# Create object
s1 = Authentication("12", "abcd")

# Access public attribute
print(s1.acc_no)

# Access private attribute via method
print(s1.get_password())

# Reset password
s1.reset_password("newpass123")
print(s1.get_password())
