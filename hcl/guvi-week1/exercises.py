# 1. Leap year
year = 2028
print(year % 400 == 0 or (year % 4 == 0 and year % 100 != 0))

# 2. Multiplication table of 5
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

# 3. Factorial of 5
fact = 1
for i in range(2, 6):
    fact *= i
print(fact)

# 4. Prime check
n = 29
is_prime = n > 1
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
        is_prime = False
        break
print("Prime" if is_prime else "Not prime")

# 5. Reverse digits
num, rev = 1234, 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print(rev)
