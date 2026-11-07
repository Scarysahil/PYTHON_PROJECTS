experience = int(input("Enter your years of experience: "))
rating = int(input("Enter your performance rating (1-5): "))
salary = int(input("Enter your current salary: "))


if experience >= 10 and rating > 4 and salary >= 60000:
    print("Congratulations! You are eligible for the employer bonus of 20%.")
elif experience >= 10 and rating > 3 and salary >= 50000:
    print("Congratulations! You are eligible for the employer bonus of 10%.")
else:
    print("Sorry! You are not eligible for the employer bonus.")
     