a = int(input("Enter a number : "))
b = int(input("Enter another number : "))
c = int(input("Enter one more number : "))
a= a.strip()

if a > b and a > c:
    print("The largest number is:", a)
elif b > a and b > c:
    print("The largest number is:", b)
else:
    print("The largest number is:", c)
