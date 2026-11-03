### HW4: Stock Market Trading Simulation:
import json # use json for converting dictionary to .json file in saveResults function

def meanReversionStrategy(prices: list):
    bought = 0 # the price of stock purchased
    first_bought = 0 # the first-bought stock price
    profit = 0 # overall total profit

    for i in range(5, len(prices)):
        curr_price = prices[i]
        mov_sum = sum(prices[i-5:i])
        mov_avg = mov_sum/5

        # Buy if price is less than 98% of 5-day moving avg (and no bought stock)
        if curr_price < (mov_avg * 0.98) and not bought:
            bought = curr_price
            if not first_bought: # record the first stock purchased (if at all)
                first_bought = curr_price
            print(f"Buy at: {curr_price}")
        # Sell if price is greater than 102% of 5-day moving avg (and possessing bought stock)
        elif curr_price > (mov_avg * 1.02) and bought:
            curr_profit = round(curr_price - bought, 2)
            profit += curr_profit
            bought = 0 # reset bought stock price
            print(f"Sell at: {curr_price}")
            print(f"Trade Profit: {curr_profit}")
        else:
            pass
    
    # Find percentage returns of overall profit compared to the first-bought stock price
    try:
        returns = round((profit/first_bought)*100, 2)
    # If no stock was bought, then there is no return
    except ZeroDivisionError:
        returns = 0
    
    print("-----------------------")
    print(f"Total Profit: {round(profit, 2)}")
    print(f"First Buy: {first_bought}")
    print(f"Percent Return: {returns}%")
    print()
    return profit, returns # return total profit and percentage return


def simpleMovingAverageStrategy(prices: list):
    bought = 0 # the price of stock purchased
    first_bought = 0 # the first-bought stock price
    profit = 0 # overall total profit

    for i in range(5, len(prices)):
        curr_price = prices[i]
        mov_sum = sum(prices[i-5:i])
        mov_avg = mov_sum/5

        # Buy if price is greater than 5-day moving avg (and no bought stock)
        if curr_price > mov_avg and not bought:
            bought = curr_price
            if not first_bought: # record the first stock purchased (if any)
                first_bought = curr_price
            print(f"Buy at: {curr_price}")
        # Sell if price is less than 5-day moving avg (and possessing bought stock)
        elif curr_price < mov_avg and bought:
            curr_profit = round(curr_price - bought, 2)
            profit += curr_profit
            bought = 0 # reset bought price
            print(f"Sell at: {curr_price}")
            print(f"Trade Profit: {curr_profit}")
        else:
            pass

    # Find percentage return from trading strategy compared to first-bought stock price
    try:
        returns = round((profit/first_bought)*100, 2)
    # If no stock was purchased, then there is no return
    except ZeroDivisionError:
        returns = 0
    
    print("-----------------------")
    print(f"Total Profit: {round(profit, 2)}")
    print(f"First Buy: {first_bought}")
    print(f"Percent Return: {returns}%")
    print()
    return profit, returns # return total profit and percentage return


def saveResults(results: dict):
    # Open results.json, dump results from all stocks into file
    with open("/workspaces/data_5500_homework/HW4/results.json", "w") as file:
        json.dump(results, file)

# Initiate tickers (the short-hand names of all stocks), and the results dictionary
tickers = ["AAPL", "ADBE", "AMZN", "BA", "BTC", "FB", "GOOG", "MSFT", "SHOP", "TSLA"]
results = {}

# For each stock...
for ticker in tickers:
    # Open corresponding file, and read all prices for that stock into a list
    file = open(f"/workspaces/data_5500_homework/HW4/{ticker}.txt")
    lines = file.readlines()
    prices = [round(float(line), 2) for line in lines]

    # Run the Mean Reversion Strategy for the stock, return profit and percent return
    print(f"{ticker} Mean Reversion Strategy Output:")
    mr_profit, mr_returns = meanReversionStrategy(prices)

    # Run the Simple Moving Average Strategy for the stock, return profit and percent return
    print(f"{ticker} Simple Moving Average Strategy Output:")
    sma_profit, sma_returns = simpleMovingAverageStrategy(prices)

    # Add the stock prices, Mean Reversion profit and return, and Simple Moving Avg profit and return to results dictionary
    results[f"{ticker}_prices"] = prices
    results[f"{ticker}_mr_profit"] = mr_profit
    results[f"{ticker}_mr_returns"] = mr_returns
    results[f"{ticker}_sma_profit"] = sma_profit
    results[f"{ticker}_sma_returns"] = sma_returns

# Save results to .json file
saveResults(results)
