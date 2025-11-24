Information = {
    "Name": "Raisa",
    "ID": "1111",
    "Course": "Web Development",
    "Currently Doing": "Coding"
}

# Check type of variable
print(type(Information))     
print(Information["Course"])

# Create an empty dictionary

Information_null ={}

# Now adding info on empty dictonary
Information_null["Name"] = "Nafisa"
Information_null["ID"] = "2222"
print(Information_null)


# Nested dictionary example

Student = {

    "Name": "Raisa",
    "Subject": {
        "Data Science": 90,
        "Image Processing": 90,
        "Physics": 90,
        "C#": 90
    }
}

print(Student)
print(Student["Subject"]["Physics"])

# show the heading names
print(Student.keys())

#show the values inside heading
print(Student.values())

print(Student.get("Subject"))