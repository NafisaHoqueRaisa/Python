# # Class Method
# # Class Variable modification

class Student:
    name = "Nafisa Hoque Raisa"

    @classmethod
    def Change_Name(self, new_name):
        self.name = new_name


Student.Change_Name("Hamida Shilpy")
print(Student.name)


# #Another

class Earthquake:
      Possibility = "50/50 chance"

      @classmethod
      def Change_Possibility(self,new_Possibility):
           self.Possibility = new_Possibility

Earthquake.Change_Possibility("Earthquake will not happen")
print(Earthquake.Possibility)



# # Object-Oriented Programming (OOP)

# # and specifically:

# # → Creating a class
# # → Using a constructor (__init__)
# # → Creating an object (instantiation)
# # → Accessing instance attributes

class Student:
    def __init__(self , name , marks , location):
        self.name = name 
        self.marks = marks 
        self.location = location
    
    def own(self):
        print(" This is Rai")

s1 = Student("Raisa", 90, "Station-road")
print(s1.name, s1.marks, s1.location)

s1.own()

#Another
class winter:
    def __init__(self,Hoddie,Jacket,Sweater):
        self.Hoddie = Hoddie
        self.Jacket = Jacket
        self.Sweater = Sweater

    def own(self):
      print("This is Raisa")
    

s1 = winter("Red","Green","Blue")
print(s1.Hoddie,s1.Jacket,s1.Sweater)


s1.own()

