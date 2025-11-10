# Calculate total balance of all customers (using list)

balances = [1200, 2500, 3400, 500, 760]
total_balance = sum(balances)
print("Total balance in bank:", total_balance)

# Calculate total balance of all customers (using list comprehension)
balances = [1200, 2500, 3400, 500, 760]
high_balance = [b for b in balances if b > 2000]
print("High balance customers:", high_balance)

# Store account details (using dictionary)
accounts = {
    "A101": {"name": "Ravi", "balance": 1200},
    "A102": {"name": "Priya", "balance": 3500},
}
for acc, details in accounts.items():
    print(f"Account {acc}: {details['name']} - Balance {details['balance']}")

#Transaction update (using dictionary)
accounts = {
    "A101": {"name": "Ravi", "balance": 1200},
    "A102": {"name": "Priya", "balance": 3500},
}
for acc, details in accounts.items():
    print(f"Account {acc}: {details['name']} - Balance {details['balance']}")


#Calculate interest (using tuples)
customer = ("A101", "Ravi", 1200)
rate = 0.05
interest = customer[2] * rate
print(f"Interest for {customer[1]}:", interest)
