# Step 1: Import the tools
from sklearn.tree import DecisionTreeClassifier # type: ignore

# Step 2: Our training data
# X = features (temperature), y = labels (weather type)
X = [[30], [10], [22], [5]]  # Temperatures
y = ["hot", "cold", "warm", "cold"]  # Labels

# Step 3: Create the model
model = DecisionTreeClassifier()

# Step 4: Train the model
model.fit(X, y)

# Step 5: Make a prediction
# Let's predict the weather type at 28 degrees
prediction = model.predict([[22]])
print("Predicted weather:", prediction[0])
