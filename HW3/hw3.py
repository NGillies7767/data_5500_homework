
# Note: your file path below needs to match the full file path of the file your created in your environment
# You can check that your file path by right clicking on it and copying the file path

'''
file = open("/home/ubuntu/environment/hw4/TSLA.txt")

lines = file.readlines()

for line in lines:

    price = float(line)

    price = round(price, 2) # to round the price to 2 decimals

    print(price)
'''

'''
Loop through all the prices, calculating a 5 day moving average each time. 
Each iteration of the loop should update the current_price (the newest line), and the 5 day moving average (the average of the previous 5 days).
Add an if statement which checks to see if the current price is below the 5 day moving average * .98.  If it is, “buy” the stock, meaning keep track of the price you bought at.  Update a variable called “buy” with the buy price.
Add an elif statement along with the if statement which checks to see if the current price is above the 5 day moving average * 1.02.  If it is, “sell” the stock, meaning calculate the profit of that trade: sell - buy.  You want to buy low and sell high, so sell - buy is hopefully positive.
Add an else statement along with the if else if which does not buy or sell.
'''

# the basic logic, explained above, will look like this
# this is not the complete logic, but you are allowed to copy/paste and start with this

'''
Current_price = #the next price in the list
Avg_price = #average price for the 5 previous days
if current_price < average * 0.98:
    #buy
    #update buy variable
    #update first_buy variable if this is the first time you buy
elif current_price > average * 1.02:
    #sell
    #calculate profit of this individual trade
    #keep a running total of all profit
else: 
    # do nothing this iteration
'''

'''
Keep track of the first price you buy.
Keep track of the profit each time you sell.  Print out the profit for each trade.  Keep a running total of profit from all trades.
After the loop is complete, calculate the final_profit_percentage and print it to the console:
    final_profit_percentage = ( total_profit / first_buy ) * 100
'''

'''
Round the stocks prices to two decimals using the round() function, as shown in the code example above.
Also round the output so they are two decimals as well.
Add a "%" sign to your output.
'''