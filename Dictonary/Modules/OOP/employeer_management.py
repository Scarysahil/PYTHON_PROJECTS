class Employee:
    def __init__(self, name, age, salary, department):
        self.name = name
        self.age = age
        self.salary = salary
        self.department = department

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}, Department: {self.department}")


Manage = []
for i in range (5):
            Name = input("Enter employee's name: ")
            Manage.append(Name)
            Age = int(input("Enter employee's age: "))
            Manage.append(Age)
            Salary = float(input("Enter employee's salary: "))
            Manage.append(Salary)
            Department = input("Enter employee's department: ")
            Manage.append(Department)
            
            employee = Employee(Name, Age, Salary, Department)
            Manage.append(employee)
            print(f"{employee.name} is working in {employee.department} salary {employee.salary} for {employee.age}years.")


    