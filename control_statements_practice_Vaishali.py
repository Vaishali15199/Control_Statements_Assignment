"""
Python Control Statements - Assignment 2
Name: Vaishali
"""

# --------------------------------------------------
# Program 1: Check if a number is positive, negative, or zero
# --------------------------------------------------
num = float(input("Enter a number: "))

if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 2: Find the largest of three numbers
# --------------------------------------------------
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 3: Print all even numbers from 1 to 20
# --------------------------------------------------
print("Even numbers from 1 to 20:")
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 4: Calculate factorial using while loop
# --------------------------------------------------
n = int(input("Enter a number to find factorial: "))
fact = 1
i = 1

while i <= n:
    fact = fact * i
    i = i + 1

print("Factorial of", n, "is", fact)

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 5: Demonstrate break and continue
# --------------------------------------------------
print("Demonstrating break and continue:")
for i in range(1, 11):
    if i == 5:
        continue
    if i == 9:
        break
    print(i)

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 6: Demonstrate pass statement
# --------------------------------------------------
print("Demonstrating pass statement:")
for i in range(1, 6):
    if i == 3:
        pass
    else:
        print("Current number:", i)

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 7: Nested if example (FIXED)
# --------------------------------------------------
num = int(input("Enter a number: "))

if num > 0:
    if num % 2 == 0:
        print("Positive Even Number")
    else:
        print("Positive Odd Number")
else:
    print("Negative Number")

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 8: Print a simple triangle pattern
# --------------------------------------------------
print("Triangle Pattern:")
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 9: Numbers divisible by both 3 and 5 (1 to 50)
# --------------------------------------------------
print("Numbers divisible by both 3 and 5 between 1 and 50:")
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

print("\n----------------------------------\n")

# --------------------------------------------------
# Program 10: Find sum of digits of a number
# --------------------------------------------------
num = int(input("Enter a number to find sum of digits: "))
total = 0

while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

print("Sum of digits:", total)
