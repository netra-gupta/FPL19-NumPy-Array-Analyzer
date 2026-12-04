import matplotlib.pyplot as plt
import numpy as np

# Sample 2 includes negative values and zero.
original = np.array([-10, 0, 5, -5, 15, 20])
updated = original + 5
indices = np.arange(len(original))

plt.figure(figsize=(8, 5))
plt.plot(indices, original, marker="o", label="Original array")
plt.plot(indices, updated, marker="s", label="Array after adding 5")
plt.xlabel("Index")
plt.ylabel("Value")
plt.title("FPL19: Original Array vs. Array + 5")
plt.xticks(indices)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("charts/array_comparison.png", dpi=150)
