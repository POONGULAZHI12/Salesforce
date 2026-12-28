n = int(input("Enter number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


n = int(input("Enter number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# 4. Multiplication table
n = int(input("Enter number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# 5. Sum of first n numbers
n = int(input("Enter limit: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)