import matplotlib.pyplot as plt  # type: ignore

labels = ['AI', 'Data Science', 'ML', 'Deep Learning']
sizes = [30, 25, 25, 20]

plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
plt.title("Interest in AI Fields")
plt.show()
