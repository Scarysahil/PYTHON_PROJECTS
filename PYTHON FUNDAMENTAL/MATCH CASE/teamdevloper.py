department = input("Enter your department: ")

match department:
    case "IT":
        print("Python developer team.")
    case "Marketing":
        print("You are in the Marketing department.")
    case "Sales":
        print("You are in the Sales department.")
    case _:
        print("Invalid department entered.")