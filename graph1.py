import matplotlib.pyplot as plt # type: ignore

models = ['Model A', 'Model B', 'Model C']
accuracy = [0.85, 0.9, 0.78]

plt.title("Model Accuracy Comparison")
plt.xlabel("Models")
plt.ylabel("Accuracy")
plt.pie(accuracy, labels=models, autopct='%1.1f%%', startangle=140)
plt.show()
