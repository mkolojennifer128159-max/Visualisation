import matplotlib.pyplot as plt
import numpy as np

x = np.random.rand(50) * 100
y = np.random.rand(50) * 100
colors = np.random.rand(50)       
sizes = np.random.rand(50) * 300  


plt.figure(figsize=(8,5))
scatter = plt.scatter(x, y,
                      c=colors,
                      s=sizes,
                      cmap='viridis',
                      alpha=0.7,
                      edgecolors='black',
                      marker='o',
                      label='Data Points')


plt.colorbar(scatter, label='Color Scale')


plt.title("Scatter Plot Example", fontsize=16)
plt.xlabel("X Values", fontsize=12)
plt.ylabel("Y Values", fontsize=12)


plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()

plt.show()
