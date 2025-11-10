flowers = ["tulip", "rose", "daisy"]
print(flowers[1])  # Output: rose

# Modifying an element
flowers[1] = "sunflower"  # Changes "rose" to "sunflower"
print(flowers)  # Output: ['tulip', 'sunflower', 'daisy']
# Adding a new flower
flowers.append("lily")
print(flowers)  # Output: ['tulip', 'sunflower', 'daisy', 'lily']
# Removing a flower
flowers.remove("daisy")
print(flowers)  # Output: ['tulip', 'sunflower', 'lily']# Step 1: Import the tools
from sklearn.tree import DecisionTreeClassifier # type: ignore
flowers.insert(1, "orchid")  # Inserts at index 1
print(flowers)  # Output: ['tulip', 'orchid', 'sunflower', 'daisy', 'lily']
removed_flower = flowers.pop(0)  # Removes item at index 0
print(removed_flower)  # Output: tulip
print(flowers)  # Output: ['orchid', 'sunflower', 'lily']
flowers.clear()
print(flowers)  # Output: []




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
prediction = model.predict([[28]])

print("Predicted weather:", prediction[0])
# Output: Predicted weather: warm
