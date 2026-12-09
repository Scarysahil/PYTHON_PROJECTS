def student_info(*args, **kwargs):
    print(args)
    print(kwargs)

student_info("Sahil", "Vanshi", age=20, major="Computer Science")