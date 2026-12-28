print("PYTHON BASELINE ASSESSMENT")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Name:", name)
print("Age:", age)

if age >= 18:
    print("Adult")
else:
    print("Minor")

numbers = [10, 20, 30, 40, 50]

print("Total:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))