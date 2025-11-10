# Import libraries
from sklearn.linear_model import LinearRegression # type: ignore
# Import pandas for data handling

# Step 1: Prepare training data

# X = input (hours studied), y = output (exam score)
X = [[1], [2], [3], [4], [5]]   # Notice: 2D list (each inner list = one sample)
y = [50, 55, 65, 70, 75]        # Exam scores

# Step 2: Create the model
model = LinearRegression()

# Step 3: Train the model (learn the pattern)
model.fit(X, y)

# Step 4: Make predictions
# Predict score if a student studies for 8 hours
predicted_score = model.predict([[8]])

# Step 5: Print results
print("Predicted score for 8 hours of study:", predicted_score[0])
print("Model slope (m):", model.coef_[0])
print("Model intercept (b):", model.intercept_)
