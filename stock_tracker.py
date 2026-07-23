# CodeAlpha Internship
# Stock Portfolio Tracker

print("=" * 45)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 45)

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300,
    "AMZN": 200
}

total = 0

# Open file to save output
file = open("portfolio.txt", "w")

while True:
    stock = input("\nEnter Stock Name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    value = stock_prices[stock] * quantity
    total += value

    print(f"{stock} = ₹{value}")

    file.write(f"{stock} - {quantity} shares = ₹{value}\n")

file.write(f"\nTotal Investment = ₹{total}")
file.close()

print("\n==============================")
print("Total Investment = ₹", total)
print("Portfolio saved to portfolio.txt")
print("==============================")