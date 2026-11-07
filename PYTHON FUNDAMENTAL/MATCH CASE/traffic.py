traffic = int(input("Enter the traffic light color (1 for Red, 2 for Yellow, 3 for Green): "))

match traffic:
    case 1:
        print("Stop! The light is Red.")
    case 2:
        print("Caution! The light is Yellow.")
    case 3:
        print("Go! The light is Green.")
    case _:
        print("Invalid input! Please enter 1, 2, or 3.")