# Checking for loan approval or not 
AGE = int(input("Enter your age: "))
INCOME = int(input("Enter your income: "))
Credit_Score = int(input("Enter your credit score: "))

if AGE >=21 and  INCOME >=30000 and Credit_Score >= 700:
    print("Congratulations! You are eligible for the loan.")
else:
    print("Sorry! You are not eligible for the loan.")






