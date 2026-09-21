import random # For Programming Activity 4

"""
Programming Activity 1

Write a program which can adds up the numbers in the series:
1/2 + 1/4 + 1/8 + 1/16 + 1/32 for 1000 iterations.
create a variable for the denominator
for loop for 1000 iterations
start for loop at 1, go to 1000
variable to track the sum
What number is the result?
"""

sum = 0
for i in range(1,1001):
    denom = 2**i
    sum += 1/denom
print(sum)
# The sum is about 1.0

"""
Programming Activity 2

Create a list called "colors" and assign it with your 3 favorite colors, as strings. Write a for loop to iterate through the list and print the values 
in the list.
- Create the list and assign the values.
- For loop through the values in the list.
"""

colors = ["blue", "green", "orange"]
for color in colors:
    print(color)

"""
Programming Activity 3

Update the loop in activity 2 to not only iterate through the colors in the list, but also iterate through each character in each string.
- Nested for loop, to iterate through the characters in each color.
"""

colors = ["blue", "green", "orange"]
for color in colors:
    for c in color:
        print(c)

"""
Programming Activity 4

Create a list that stores 10 random integers. Start with an empty list, then use the append(), and the random.randint() function to generate the list.
- Create an empty list.
- For loop 10 times and append a random number each time.
"""

random_ints = []
for i in range(10):
    random_ints.append(random.randint(0, 100))
print(random_ints)

"""
Programming Activity 5

Using the list you generated in programming activity 3, extend your program to check if there are 2 even numbers in a row.
If there are two even numbers in a row, print the numbers.
- There's a few ways to approach this, you could:
      1. use the index operator: lst[count] and lst[count+1]
      2. use slice operator: lst[count:count+2]
      3. use separate to store previous or next, and check if those are even
- No matter which way you chose you need to:
- Each iteration in the loop check if the current number and next number are both even.
"""

# Using the list of randomly generated integers in Programming Activity 4
for i in range(1, len(random_ints)):
    if random_ints[i-1] % 2 == 0 and random_ints[i] % 2 == 0:
        print(f"The values {random_ints[i-1]} and {random_ints[i]} are both even!")

"""
Programming Activity 6

Write a Python program that creates a list of all even numbers from 2 to 100 using list comprehension.
"""

all_even = [i for i in range(2,101) if i % 2 == 0]
print(all_even)

"""
Programming Activity 7

Write a Python program that takes a list of strings as input, where some strings might have leading or trailing spaces.
Use list comprehension to remove these spaces from each string in the list.
"""

sample_text = ["  fish", " are ", "friends,   ", " not", "food"]
nemo = [sample.strip() for sample in sample_text]
print(nemo)

"""
Programming Activity 8

Write a program which determines whether a child can sit in the front seat  of a car, using the following logic:
- if a child is 12 years old or older, they can sit in the front, regardless of weight.
- if a child is 11 years old, and over 90 pounds, they can sit in the front seat.
- if a child is under 11 years old, and over 100 pounds, they can sit in the front seat
- if a child does meet the criteria above they cannot sit in the front seat.
Your program will ask the user for a child's age and weight. Use Boolean variables to store the results of the criteria above. 
Use if statements and the Boolean variables created above to print a message to the user whether or not the child may sit in the front seat.
"""

c_age = input("What is the child's age? ")
c_wt = input("What is the child's weight (in lbs)? ")
try:
    child_age = int(c_age)
    child_wt = int(c_wt)
except:
    raise TypeError
crit_1 = c_age >= 12
crit_2 = c_age == 11 and c_wt > 90
crit_3 = c_age < 11 and c_wt > 100
if crit_1 or crit_2 or crit_3:
    print("The child can sit in the front seat.")
else:
    print("The child cannot sit in the front seat.")