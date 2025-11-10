#Store policy details (dictionary)
policies = {
    "INS001": {"holder": "Alice", "premium": 1200, "type": "Life"},
    "INS002": {"holder": "Bob", "premium": 800, "type": "Health"}
}
print("Insurance Policies:", policies)

#Find average premium (list)
premiums = [1200, 800, 950, 1100]
avg_premium = sum(premiums) / len(premiums)
print("Average Premium:", avg_premium)

#Filter health insurance customers (dictionary)
policies = {
    "INS001": {"holder": "Alice", "type": "Life"},
    "INS002": {"holder": "Bob", "type": "Health"},
    "INS003": {"holder": "Chris", "type": "Health"},
}
health_customers = [v["holder"] for v in policies.values() if v["type"] == "Health"]
print("Health Insurance Holders:", health_customers)

#Calculate total claim (list)
claims = [5000, 2500, 1000, 4500]
total_claim = sum(claims)
print("Total Claim Amount:", total_claim)

#Store and display claim details (tuple)
claim = ("C101", "Alice", 5000, "Approved")
print("Claim Details:", claim)