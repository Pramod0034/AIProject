#Store stock prices (dictionary)
stocks = {"AAPL": 170, "TSLA": 250, "GOOG": 145}
print("Stock Prices:", stocks)

#Find highest stock (dictionary)
stocks = {"AAPL": 170, "TSLA": 250, "GOOG": 145}
highest = max(stocks, key=stocks.get)
print("Highest stock:", highest, "=", stocks[highest])

#Calculate average stock price (list)
prices = [170, 250, 145, 190]
avg_price = sum(prices) / len(prices)
print("Average Stock Price:", avg_price)

#Track stock price changes (tuple)
stock_change = ("AAPL", 170, 175)  # name, old, new
change = stock_change[2] - stock_change[1]
print(f"{stock_change[0]} price change:", change)

#Store portfolio (dictionary of lists)
portfolio = {
    "Ravi": ["AAPL", "GOOG"],
    "Lina": ["TSLA", "MSFT"],
}
print("Portfolio:", portfolio)