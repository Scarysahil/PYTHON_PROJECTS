class student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Course: {self.course}")

Name = input("Enter student's name: ")
Age = int(input("Enter student's age: "))
Course = input("Enter student's course: ")
student1 = student(Name, Age, Course)
student1.display_info()