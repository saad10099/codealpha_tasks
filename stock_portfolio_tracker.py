prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140}

#asking user for their share and name of stock.

stock_name = input("Enter the stock name : ").upper()
shares = int(input("Enter the shares: "))

total_investment = 0

#finding total investment amount.

for key in prices:
    if stock_name == key:
        total_investment = prices[key] * shares
    else:
        pass

print(f"Your total Investment amount is : {total_investment}")

file_type = input("Enter the file type Store (txt/csv/NA): ").lower()

if file_type == "txt":
    with open("total_investment.txt", "w") as f:
        f.write(f"Your total Investment amount is : {total_investment}")
elif file_type == "csv":
    with open("total_investment.csv", "w") as f:
        f.write(f"Your total Investment amount is : {total_investment}")