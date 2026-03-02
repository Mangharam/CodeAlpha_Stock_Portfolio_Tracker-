stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 200
}

total = 0

print("Stock Portfolio Tracker")

while True:
    name = input("Enter stock name (or type exit): ")

    if name == "exit":
        break

    quantity = int(input("Enter quantity: "))

    if name in stocks:
        price = stocks[name]
        value = price * quantity
        total = total + value
        print("Value of stock:", value)
    else:
        print("Stock not found")

print("Total Investment:", total)

file = open("portfolio.txt", "w")
file.write("Total Investment: " + str(total))
file.close()
