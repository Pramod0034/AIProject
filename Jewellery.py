#Store product details (dictionary)
jewels = {
    "J001": {"type": "Necklace", "price": 12000},
    "J002": {"type": "Ring", "price": 5000},
}
print("Jewellery Catalog:", jewels)

#Calculate total value of stock (list)
prices = [12000, 5000, 8000, 15000]
total_value = sum(prices)
print("Total stock value:", total_value)

#Sort items by price (list)
prices = [12000, 5000, 8000, 15000]
prices.sort()
print("Sorted Prices:", prices)

#Store customer purchase (tuple)
purchase = ("Cust01", "Necklace", 12000)
print(f"{purchase[0]} bought a {purchase[1]} worth {purchase[2]}")

#Filter expensive jewellery (list comprehension)
prices = [12000, 5000, 8000, 15000]
expensive = [p for p in prices if p > 10000]
print("Expensive items:", expensive)