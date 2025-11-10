import matplotlib.pyplot as plt # type: ignore

# Example data
x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

plt.plot(x, y, marker='o')  # line with points
plt.title("Basic Line Graph Example")
plt.xlabel("X-Axis (Input)")
plt.ylabel("Y-Axis (Output)")
plt.grid(True)
plt.show()
