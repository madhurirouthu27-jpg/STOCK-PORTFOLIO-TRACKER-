
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150
}

total = 0

print("Welcome to Stock Portfolio Tracker")

n = int(input("How many stocks do you want? "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stock_prices:
        price = stock_prices[name]
        investment = price * quantity

        total = total + investment

        print("Stock:", name)
        print("Investment:", investment)

    else:
        print("Stock not available!")

print("--------------------")
print("Total Investment:", total)
print("Thank you!")
