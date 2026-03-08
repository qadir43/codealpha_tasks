# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TESLA": 250,
    "GOOGLE": 120,
    "AMZN": 140,
    "MICRO": 100
}

total_investment = 0
user_stocks = {}  # dictionary to store user input

n = int(input("\nHow many stocks do you want to enter? \t"))

for i in range(n):
    name = input("\nEnter your stock name: \t").upper()  # make uppercase to match dictionary keys
    quantity = int(input("Enter quantity: \t"))
    
    if name in stock_prices:
        total_investment += stock_prices[name] * quantity
        user_stocks[name] = quantity  # store in dictionary for file saving
    else:
        print("Stock not found!")

print("\nTotal investment value:", total_investment)

# Optional: Save to file
save = input("Do you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Tracker\n")
        file.write("=====================\n")
        for stock_name, quantity in user_stocks.items():
            price = stock_prices[stock_name]
            file.write(f"{stock_name}: Quantity={quantity}, Price={price}, Total={price * quantity}\n")
        file.write(f"\nTotal Investment: ${total_investment}\n")
    
    print("Portfolio saved to 'portfolio.txt'")