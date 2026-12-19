student = {
    "name" : "Nani",
    "age" : 23,
    "course" : "python",
    "marks" : 40
    }
print(student["name"])
print(student["age"])
print(student["course"])
print(student["marks"])

student["marks"] = 80
print("updated marks:",student["marks"])


student["city"] ="Hyd"
print("city:",student["city"])


del student["course"]
print("removed course")
print("updated student details:")
print(student)

