"""
Programming Activity 1

1. Download one year worth of stock data from yahoo finance. The instructions to do this are in the HW3 description.
2. After you have one year worth of stock data, use a for loop to iterate through the data, and calculate the average for the entire data set.
3. After you have calculated the average for the entire data set, see if you can calculate the average for the first 5 days only.  
(you will need this logic for your homework).
"""

# Open, read lines, and create list of prices from AAPL prices document
aapl = open("Program_Activities/AAPL.2023.txt")
aapl_lines = aapl.readlines()

# Calculate overall avg of AAPL prices
sum = 0
for line in aapl_lines:
    price = round(float(line), 2)
    sum += price
aapl_avg = sum/len(aapl_lines)
print(f"The average for AAPL prices: {aapl_avg}")

# Calculate 5-day avg of AAPL prices
sum = 0
for line in aapl_lines[:5]:
    price = round(float(line), 2)
    sum += price
fiveday_aapl_avg = sum/len(aapl_lines[:5])
print(f"The 5-day average for AAPL prices: {fiveday_aapl_avg}")

"""
Programming Activity 1.2 
This activity is a continuation from the last one and is meant to help you with your homework.
Write a Python program to read in the stock prices from a file, into a list.
Create a list of floats from the list of strings you read in, from step 2.
Calculate the average of the first 4 days in your list.
Calculate the average of the last 4 days in your list.
In a for loop, calculate a 4 day moving average for the floats in the list.
Add logic in the for loop to implement a simple moving average trading strategy.
Display the profit from the strategy, after the for loop has finished.
"""

# Create list of prices from AAPL prices
aapl_prices = []
for line in aapl_lines:
    price = float(line)
    aapl_prices.append(price)

# First 4-day avg for AAPL prices
sum = 0
for p in aapl_prices[:4]:
    sum += p
ffourday_aapl_avg = round(sum/len(aapl_prices[:4]), 2)
print(f"The first 4-day average for AAPL prices: {ffourday_aapl_avg}")

# Last 4-day avg for AAPL prices
sum = 0
for p in aapl_prices[:-5:-1]:
    sum += p
lfourday_aapl_avg = round(sum/len(aapl_prices[:-5:-1]), 2)
print(f"The last 4-day average for AAPL prices: {lfourday_aapl_avg}")

print("4-day moving avg. trade strategy:")
bought = False # have we bought?
profit = 0 # total profit
for i in range(4, len(aapl_prices)): # for every price (except the first 3), find the 4-day average
    sum = 0
    curr_price = aapl_prices[i]
    for p in aapl_prices[i-4:i]:
        sum += p

    # given that we know the prior 4-day avg, record it, then calculate new 4-day average
    if i > 4:
        last_avg = fourday_aapl_avg
    else:
        last_avg = 0
    fourday_aapl_avg = round(sum/len(aapl_lines[i-4:i]), 2)

    # If last avg is greater than current price and we haven't bought, then buy
    if last_avg > curr_price and not bought:
        bought_at = curr_price
        bought = True
        print(f"Bought at ${bought_at}")
    # If last avg is less than current price and we have bought, then sell and state profit
    elif last_avg < curr_price and bought:
        sold_at = curr_price
        profit += sold_at - bought_at
        bought = False
        print(f"Sold at ${sold_at}")
        print(f"Profit: ${sold_at - bought_at}")
print(f"Overall profit: ${round(profit, 2)}")

"""
Programming Activity 2

Write a program, and have the user enter their name and their favorite color, as two separate variables.
Write the sentence to a file using the with command "<name>'s favorite color is <color>"
- get two variables from user
- use the with command to open the file
- use the write function to write to the file
"""

username = input("Input your name: ")
usercolor = input("Input your favorite color: ")
with open("Program_Activities/test.txt", mode="w") as testtxt:
    testtxt.write(f"{username}'s favorite color is {usercolor}")

"""
Programming Activity 3

Write a Python program which asks the user their name.  
Store their name in a string variable. Use the Upper() function to make all of the letters in their name upper case. Then, print to the console: 
welcome, NAME ALLCAPS!.
 - using input get the user name
 - change the string to be all upper case
 - print to the console: "welcome, NAME ALLCAPS!" (adding an exclamation)
"""

username = input("Input your name: ")
username = username.upper()
print(f"welcome, {username}!")

"""
Programming Activity 4

Create a variable that stores the sentence below, and print the sentence to the console, before making any changes.
Change the first letter in the sentence to be capitalized. Change the first instance of Whoa to be whoa (all lower case),
and the second instance of Whoa to be WHOA(all upper case).
Append a exclamation point to the end of the sentence. Then re-print the sentence to the console.

sentence = "dude, I just biked down that mountain and at first I was like 
Whoa, and then I was like Whoa"
 - using the string variable sentence, change the first letter to upper 
   case using capitalize()
 - create a list called "words" that stores all the words in the sentence 
   in a list using the split() function.
 - change the first "Whoa" to "whoa", and the second "Whoa" to "WHOA".
 - append an exclamation point.
 - print the new sentence.
"""

sentence = "dude, I just biked down that mountain and at first I was like Whoa, and then I was like Whoa"
print(sentence)
mod_list = sentence.split(", ")
mod_list[0] = mod_list[0].capitalize()
mod_list[1] = mod_list[1].replace("Whoa", "whoa")
mod_list[2] = mod_list[2].replace("Whoa", "WHOA")
mod_sentence = ", ".join(mod_list)
print(mod_sentence)

"""
Programming Activity 5

Create a list with your 3 favorite colors. Display the message: "My favorite colors are: blue, white, red" ,
but use the string join function to turn the list into a comma separated string.
- create a list with 3 favorite colors: ["blue", "white", "red"]
- create a string with value "My favorite colors are: "
- convert list to a comma separated string using join()
- concatenate the two strings and print the message
"""

colors = ["red", "green", "blue"]
fav_color = "My favorite colors are: "
colorsj = ", ".join(colors)
fav_colorj = fav_color + colorsj
print(fav_colorj)

"""
Programming Activity 6

Write a program which asks the user to enter their address. Use the isalnum() function to verify the entered a valid address
- create a variable that stores the string address the user enters
- remove white space from the string
- use isalnum() on the string with no whitespace to verify all characters 
are numbers or letters
"""

user_address = input("Input your address: ")
address_list = user_address.split(" ")
for i in address_list:
    i = i.strip()
address = "".join(address_list)
if address.isalnum():
    print("The address is alphanumeric, and therefore is a valid address!")
else:
    print("The address is not alphanumeric, and therefore is not a valid address.")