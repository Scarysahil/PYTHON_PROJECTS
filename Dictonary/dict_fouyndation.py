student = {"name": "John", "age": 20, "grade": "A", "courses": ["Math", "Science", "History"]}
student.update({"name": "Jane", "age": 21 , "phone": "777-7777"})  


print(student)  
print(student["name"])  
print(student.values())


for key, value in student.items():
    print(key)