"""
TASK 2: STOCK PORTFOLIO TRACKER
Calculates the total value of stocks using predefined prices.
Concepts: dictionary, input/output, loops and arithmetic.
"""

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("Welcome to the Stock Portfolio Tracker!")
print("\nAvailable stocks and prices:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter the stock symbol and quantity you own.")
print("Type 'done' when you have finished.")

while True:
    stock_name = input("\nEnter stock symbol: ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Please choose from the displayed list.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    print("Stock added successfully!")

print("\n----- YOUR STOCK PORTFOLIO -----")

if not portfolio:
    print("No stocks were added.")
else:
    for stock_name, quantity in portfolio.items():
        value = stock_prices[stock_name] * quantity
        total_investment += value
        print(
            f"{stock_name}: {quantity} shares x "
            f"${stock_prices[stock_name]} = ${value}"
        )

    print("--------------------------------")
    print(f"Total Investment Value: ${total_investment}")

print("\nThank you for using the Stock Portfolio Tracker!")
