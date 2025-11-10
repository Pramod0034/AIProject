# Simple program demonstrating if, elif, <, <=, ==, >, >=   

Amount = int(input("I want to buy a Pen: "))

if Amount < 10:
    print("The Pen value is less than 0.")
elif Amount <= 10:
    print("The Pen value is between 0 and 10 (inclusive).")
elif Amount == 10:
    print("The Pen value is exactly 10.")
elif Amount > 10 and Amount < 30:
    print("The Pen value is greater than 10 but less than 30.")
elif Amount >= 30:
    print("The Pen value is greater than or equal to 30.")
else:
    print("The Pen value is greater than 10 but not 30 or above 30.")