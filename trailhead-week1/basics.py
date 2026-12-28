name = input("Enter your name: ")
marks = [72, 85, 90]            # list of int
average = sum(marks) / len(marks)  # float
passed = average >= 50          # bool
print(f"Name: {name}")
print(f"Average: {average:.2f}")
print("Passed:", passed)
