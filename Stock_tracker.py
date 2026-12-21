prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190
}

stock = input("Enter stock name: ").upper()

quantity = int(input("Enter quantity: "))

if stock in prices:
    total = prices[stock] * quantity

    print("Stock Name:", stock)
    print("Price:", prices[stock])
    print("Quantity:", quantity)
    print("Total Investment:", total)

else:
    print("Invalid stock name")
