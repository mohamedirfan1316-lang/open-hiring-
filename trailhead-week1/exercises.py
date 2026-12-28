# 1. Even or odd
n = 7
print("Even" if n % 2 == 0 else "Odd")

# 2. Grade from a mark
mark = 82
if mark >= 90:
    print("O")
elif mark >= 75:
    print("A")
elif mark >= 50:
    print("B")
else:
    print("Fail")

# 3. Sum of 1 to 100
total = 0
for i in range(1, 101):
    total += i
print(total)

# 4. Count missing values
data = [10, None, 25, None, 40]
missing = 0
for value in data:
    if value is None:
        missing += 1
print("Missing:", missing)

# 5. Largest number without max()
numbers = [4, 19, 7, 12]
largest = numbers[0]
for x in numbers:
    if x > largest:
        largest = x
print("Largest:", largest)
