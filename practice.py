#BANKING SECTOR
def banking_1():
    balances = [1200, 2500, 3400, 500, 760]
    print("Total balance in bank:", sum(balances))

def banking_2():
    balances = [1200, 2500, 3400, 500, 760]
    high_balance = [b for b in balances if b > 2000]
    print("High balance customers:", high_balance)

def banking_3():
    accounts = {
        "A101": {"name": "Ravi", "balance": 1200},
        "A102": {"name": "Priya", "balance": 3500},
    }
    for acc, details in accounts.items():
        print(f"Account {acc}: {details['name']} - Balance {details['balance']}")

#HEALTHCARE
def healthcare_1():
    patients = {"P001": ("John", 29, "Fever"), "P002": ("Lina", 45, "Diabetes")}
    print("Patient Records:")
    for pid, info in patients.items():
        print(pid, info)

def healthcare_2():
    diseases = ["Fever", "Cold", "Fever", "Diabetes"]
    print("Patients with Fever:", diseases.count("Fever"))

#INSURANCE
def insurance_1():
    policies = {
        "INS001": {"holder": "Alice", "premium": 1200, "type": "Life"},
        "INS002": {"holder": "Bob", "premium": 800, "type": "Health"}
    }
    print("Insurance Policies:", policies)

def insurance_2():
    premiums = [1200, 800, 950, 1100]
    avg_premium = sum(premiums) / len(premiums)
    print("Average Premium:", avg_premium)

#JEWELLERY
def jewellery_1():
    jewels = {
        "J001": {"type": "Necklace", "price": 12000},
        "J002": {"type": "Ring", "price": 5000},
    }
    print("Jewellery Catalog:", jewels)

def jewellery_2():
    prices = [12000, 5000, 8000, 15000]
    print("Total Stock Value:", sum(prices))

#STOCKS
def stocks_1():
    stocks = {"AAPL": 170, "TSLA": 250, "GOOG": 145}
    print("Stock Prices:", stocks)

def stocks_2():
    stocks = {"AAPL": 170, "TSLA": 250, "GOOG": 145}
    highest = max(stocks, key=stocks.get)
    print("Highest stock:", highest, "=", stocks[highest])