import random # For 2.6
"""
Write a Python program, which solves the problems from the book: 2.3, 2.4, 2.5, 2.6,
2.7, 2.8 (Chapter 2, page 71), and problems 3.4, 3.9, 3.11, 3.12, 3.14 (Chapter 3, page 112).
"""

# 2.3:

grade = 90 # arbitrary testing value
if grade >= 90:
    print(f"Congratulations! Your grade of {grade} earns you an A in this course")

# 2.4:

print(f"27.5 + 2 = {27.5 + 2}")
print(f"27.5 - 2 = {27.5 - 2}")
print(f"27.5 * 2 = {27.5 * 2}")
print(f"27.5 / 2 = {27.5 / 2}")
print(f"27.5 // 2 = {27.5 // 2}")
print(f"27.5 ** 2 = {27.5 ** 2}")

# 2.5:

pi = 3.14159
r = 2
diameter = 2*r
circumference = 2*pi*r
area = pi*(r**2)
print(f"Diameter: {diameter}")
print(f"Circumference: {circumference}")
print(f"Area: {area}")

# 2.6:

num = random.randint(0, 100)
if num % 2 == 0:
    print(f"The number {num} is even!")
else:
    print(f"The number {num} is odd!")

# 2.7:

num = 1024
if num % 4 == 0:
    print(f"The number {num} is a multiple of 4")
else:
    print(f"The number {num} is not a multiple of 4")

num = 2
if num % 10 == 0:
    print(f"The number {num} is a multiple of 10")
else:
    print(f"The number {num} is not a multiple of 10")

# 2.8:

print("number\tsquare\tcube")
for i in range(0, 6):
    print(f"{i}\t{i**2}\t{i**3}")

# 3.4:

for i in range(0,2):
    for j in range(0,7):
        print('@', end="")
    print()

# 3.9:

long_int = input("Input a 7 to 10 digit integer: ")
digits = []
try:
    if len(long_int) < 7 or len(long_int) > 10:
        print("Incorrect digit length, integer must be between 7 to 10 digits")
        raise Exception
    long_int = int(long_int)
except:
    raise TypeError
while long_int > 0:
    digits.insert(0, long_int % 10)
    long_int //= 10
for digit in digits:
    print(digit)

# 3.11:

gallons = 0
mpg = []
while True:
    gallons = float(input("Enter the gallons used (-1 to end): "))
    if gallons == -1:
        break
    miles = float(input("Enter the miles driven: "))
    print(f"The miles/gallon for this tank was {miles/gallons:.2f}")
    mpg.append(miles/gallons)
try:
    print(f"The overall average miles/gallon was {sum(mpg)/len(mpg)}")
except ZeroDivisionError:
    print("No average available")

# 3.12:

num = input("Input a 5-digit number: ")
try:
    if len(num) != 5:
        raise Exception
    num = int(num)
except:
    raise TypeError
if num // 1000 == (num % 10)*10 + (num % 100)//10:
    print(f"{num} is a palindrome!")
else:
    print(f"{num} is not a palindrome")

# 3.14:

denom = 1 # denominator for pi sequence
pi = 0 # inital value for pi
two_digit = False # have we found 3.14?
two_digit_reached = False # have we previously found two rows of 3.14? (To prevent spam)
three_digit = False # have we found 3.141?

for i in range(3000):
    three_digit = pi // 0.001 == 3141 # checks previous iteration if pi is 3.14
    two_digit = pi // 0.01 == 314 # checks previous iteration if pi is 3.141

    if i % 2 == 0: # if iteration is even, then add to sum of pi
        pi += 4/denom
    else: # if iteration is odd, then substract from sum of pi
        pi -= 4/denom

    # check if previous and current sequence of values are 3.14 and 3.141,
    # then print iteration that this occurred
    if pi // 0.001 == 3141 and three_digit:
        print(f"Iteration to reach 3.141: {i+1}")
        break
    elif pi // 0.01 == 314 and two_digit and not two_digit_reached:
        print(f"Iteration to reach 3.14: {i+1}")
        two_digit_reached = True

    # increase denominator by 2
    denom += 2

# Iteration to reach 3.14: 628
# Iteration to reach 3.141: 2455