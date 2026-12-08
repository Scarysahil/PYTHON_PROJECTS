month_days =[0,31,28,31,30,31,30,31,31,30,31,30,31]

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0 or year % 400 == 0)

year = int(input("Enter a year: "))

if is_leap(year):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

def days_in_month(year, month1):
    if month1 < 1 or month1 > 12:
        return "Invalid month"
    if month1 == 2 and is_leap(year1):
        return 29
    return month_days[month1]

year1 = int(input("Enter a year: "))
month1 = int(input("Enter a month: "))

print(is_leap(2020))
print(days_in_month(year1, month1))

