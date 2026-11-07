correct_pin = 2326
balance = 100000
attempts = 0

pin = int(input("Enter your pin: "))

if pin == correct_pin:
    print("Access granted")
    print("Your balance is: ", balance)
else: 
    print("access denied")

print("1.check balance")
print("2.withdraw")
print("3.deposit")

choice = int(input("Choose an option: "))

if pin == correct_pin:
    if choice == 1:
        print("You balance is : ", balance)
    elif choice == 2:
        amount = int(input("Enter the amount you want to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("Withdrawal successful. Your new balance is: ", balance)
        else:
            print("Insufficient funds.")
    elif choice == 3:
        amount = int(input("Enter the amount you want to deposit: "))
        balance += amount
        print("Deposit successful. Your new balance is: ", balance)


