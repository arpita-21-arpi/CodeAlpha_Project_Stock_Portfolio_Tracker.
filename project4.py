# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

# Number of different stocks
n = int(input("Enter number of stocks: "))

# Input stock details
for i in range(n):
    stock_name = input("Enter stock symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = quantity
    else:
        print("Stock not available in price list.")

# Calculate total investment
print("\nPortfolio Summary")
print("------------------")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print("\nTotal Investment Value = $", total_investment)

# Save result to a text file
with open("portfolio_report.txt", "w") as file:
    file.write("Portfolio Summary\n")
    file.write("------------------\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nReport saved to portfolio_report.txt")