import statistics


# marks = [78, 85, 90, 67, 88, 92, 76, 85, 95]
name = input("Enter your name:")


def calculate_statistics(marks):
    mean_marks = statistics.mean(marks)
    median_marks = statistics.median(marks)
    mode_marks = statistics.mode(marks)
    return mean_marks, median_marks, mode_marks

marks_list = []
for i in range(5):
    mark = int(input(f"Enter marks for {name}: "))
    marks_list.append(mark)

mean_marks, median_marks, mode_marks = calculate_statistics(marks_list)


print(f"All subject marks for {name}: {marks_list}")
print("Mean of marks:", mean_marks)
print("Median of marks:", median_marks)
print("Mode of marks:", mode_marks)