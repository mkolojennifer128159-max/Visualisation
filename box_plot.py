import matplotlib.pyplot as plt
import numpy as np

data = [
    np.random.normal(50, 10, 100),
    np.random.normal(60, 15, 100),
    np.random.normal(70, 20, 100)
]

plt.figure(figsize=(8, 5))
plt.boxplot(
    data,
    patch_artist=True,
    notch=True,
    labels=['Set 1', 'Set 2', 'Set 3'],
    boxprops=dict(facecolor='lightblue'),
    medianprops=dict(color='red')
)

plt.title("Box Plot Example")
plt.xlabel("Data Sets")
plt.ylabel("Values")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
