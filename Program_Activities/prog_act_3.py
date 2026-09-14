"""
Programming Activity 1

 1. make a variable called apple_price (set it to whatever you want)
 2. make a variable called number_purchased (set it to whatever you want)
 3. make a variable called tax and set it equal to 1.07
 4. make a variable, total_bill and calculate it by: total_bill = apple_price * number_purchased * tax
 5. print clearly and cleanly how many apples were purchased and the total_bill
 6. add a check before the final print statement to see if total_bill is equal to 0.  If so, print a message to the user to check their inputs.
"""

apple_price = float(3)
number_purchased = 10
tax = 1.07
total_bill = apple_price * number_purchased * tax
if total_bill == 0:
    print("Total bill is $0, check your inputs!")
else:
    print(f"You bought {number_purchased} apple(s) for ${apple_price:.02f} per apple\nTotal bill: ${total_bill:.02f}")

"""
Programming Activity 2

Write a program that asks the user how old they are, and what age they would like to live to.
Calculate how long they have left to live (approximately), and then print a friendly message telling the user how long they have to 
live.
"""

age = input("How old are you? ")
agemax = input("How old would you like to live to? ")
try:
    age = int(age)
    agemax = int(agemax)
    agedif = agemax - age
except:
    raise TypeError
if agedif >= 1:
    print(f"Congratulations, you have {agedif} {"years" if agedif > 1 else "year"} left to live!")
else:
    print("Congratulations, you have less than a year left to live!")

"""
Programming Activity 3

Write a program that gets a user's score in this class, as a percentage i.e. 90 or 95.
Write an if statement that checks to see if their score is equal to or greater than 93.
If so, print "Congratulations you got an A" else print "Congratulations, you still learned a ton!!!!"
"""

score = input("What is your percentage score in this class? ")
try:
    score = int(score)
except:
    raise TypeError
if score >= 93:
    print("Congratulations you got an A")
else:
    print("Congratulations, you still learned a ton!!!!")

"""
Programming Activity 4

Write a program that asks the user the year they were born.
Display a message telling the user what generation they belong to based on the following rules/years:
 - Zoomer 1997
 - Millennial 1981
 - Gen X 1965
 - Baby Boomer 1946
"""

birth_year = input("What year were you born? ")
try:
    birth_year = int(birth_year)
except:
    raise TypeError
if birth_year >= 1997:
    print("You are a Zoomer!")
elif birth_year >= 1981:
    print("You are a Millenial!")
elif birth_year >= 1965:
    print("You are Gen X!")
elif birth_year >= 1946:
    print("You are a Baby Boomer!")
else:
    print("Congratulations, you are part of an ancient generation!")

"""
Programming Activity 5

Write a program which asks the user their age, then using a while loop displays the year they were born, using the following rules:
 - continue the loop while age is greater than 1
 - print each time "you were alive in year: " current_year
 - decrease age and current_year by one each time
 - add an else saying "you were born in year: " current_year
"""

age = input("What is your age? ")
try:
    age = int(age)
except:
    raise TypeError
current_year = 2026
while age > 1:
    print("You were alive in year:", current_year)
    age -= 1
    current_year -= 1
else:
    current_year -= 1
    print("You were born in year:", current_year)

"""
Programming Activity 6

Write a program that prints all the multiples of 5, from 5 to 95 using a for loop. 
"""

for i in range(100):
    if i % 5 == 0:
        print(i)

"""
Programming Activity 7

Write a program that prints all the multiples of 5, from 5 to 95 using a while loop.
"""

num = 0
while num < 100:
    if num % 5 == 0:
        print(num)
    num += 1

"""
Programming Activity 8

Write a program which can tell if a 3 digit number is a palindrome. 
 - Create a variable, which stores user input. Prompt the user to enter a 3 digit number. 
 - Convert the user input into a integer (int). To get the first digit alone, floor division by 100. 
 - To get the 3rd digit alone, modulus by 10. 
 - Check if the first digit and 3rd digit are the same. 
 - If they are the same print("palindrome!!!!"). 
 - Else print("not palindrome!")
"""

num = input("Enter a three digit number: ")
try:
    num = int(num)
except:
    raise TypeError
first_dig = num // 100
third_dig = num % 10
if first_dig == third_dig:
    print("Palindrome!!!!")
else:
    print("Not palindrome!")