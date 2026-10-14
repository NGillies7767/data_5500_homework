### HW3: Nicolis Gillies:

file = open("HW3/TSLA.txt") # Open TSLA.txt file and read the lines
lines = file.readlines()

prices = [] # empty list to store prices

# for each line in TSLA.txt...
for line in lines:

    # make the price a float value with 2 decimal points, append to list of prices
    price = float(line)
    price = round(price, 2)
    prices.append(price)


first_buy = 0 # price of first stock purchase (also is a boolean! zero = False, nonzero = True)
bought = False # have we bought stock?
total_profit = 0 # overall total profit

# for every price AFTER the first 5 prices... (to calculate the prior 5-day moving average)
print("TSLA Mean Reversion Strategy Output (2025-2026):")
for i in range(5, len(prices)):

    # find the current price and determine the 5-day moving avg from the 5 prior prices
    curr_price = prices[i]
    fdm_sum = sum(prices[i-5:i])
    fdm_avg = fdm_sum/5

    # if current price is less than 98% of the 5-day moving avg, and we have not bought stock, we buy stock!
    if (curr_price < (fdm_avg * 0.98)) and not bought:
        
        # buy stock at current price, indicate we have bought stock
        buy = curr_price
        bought = True
        print(f"buy at: \t{buy} (iteration {i})")
        # if this stock purchase is our first buy, save price of first stock buy
        # and also indicates we bought our first stock
        if not first_buy:
            first_buy = curr_price

    # else if current price is more than 102% of the 5-day moving avg, and we have bought stock, we sell stock!
    elif (curr_price > fdm_avg * 1.02) and bought:

        # sell stock at current price, indicate we no longer have bought stock
        sell = curr_price
        bought = False
        print(f"sell at:\t{sell}")
        # calculate trade profit for current exchange, round to 2 decimals, add to overall profit
        profit = sell - buy
        curr_profit = round(profit, 2)
        print(f"trade profit:\t{curr_profit}")
        total_profit += curr_profit

    # else, we don't buy nor sell
    else:
        # skip, move to next day
        continue


# Time to print results!
print("----------------------------------")
print(f"Total profit:\t{total_profit}")
print(f"First buy:\t{first_buy}")

# Calculate percent return of overall profit compared to the first purchase of stock
profit_percent = (total_profit/first_buy)*100
profit_percentage = round(profit_percent, 2)
print(f"% return:\t{profit_percentage}%")
