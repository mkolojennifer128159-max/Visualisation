import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D', 'E']
values = [10, 25, 15, 30, 20]

plt.figure(figsize=(8, 5))
plt.bar(
    categories,
    values,
    color='skyblue',
    edgecolor='black',
    linewidth=1.5,
    width=0.6,
    label='Values'
)

plt.title("Bar Plot Example")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.show()
