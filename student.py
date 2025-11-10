import pandas as pd # type: ignore

# Load the CSV file
data = pd.read_csv("students.csv")

# Display the first few rows
print(data.head())
# Display summary statistics
import pandas as pd # type: ignore

# Load the CSV file
data = pd.read_csv("students.csv")

# Display the first few rows
print(data.head())
# Features (input): Math, Science, English scores
X = data[["Math", "Science", "English"]]

# Labels (output): Yes/No
y = data["Passed"]

from sklearn.tree import DecisionTreeClassifier # type: ignore

# Create and train the model
model = DecisionTreeClassifier()
model.fit(X, y)

# Make a prediction
new_student = [[85, 90, 80]]  # Example scores
prediction = model.predict(new_student)
print("Prediction for new student:", prediction[0])
print(data.describe())  # Summary statistics    