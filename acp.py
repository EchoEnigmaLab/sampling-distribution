import numpy as np
import matplotlib.pyplot as plt
population = np.random.exponential(scale=2, size=100000)
plt.hist(population, bins=50, density=True, color='skyblue', edgecolor='black')
plt.title("Original Population (Exponential Distribution)")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
def sample_means(sample_size, num_samples):
    means = []
    for _ in range(num_samples):
        sample = np.random.choice(population, size=sample_size)
        means.append(np.mean(sample))
    return means
sample_sizes = [5, 30, 100]
plt.figure(figsize=(15, 5))

for i, size in enumerate(sample_sizes):
    means = sample_means(sample_size=size, num_samples=1000)
    plt.subplot(1, 3, i+1)
    plt.hist(means, bins=30, density=True, color='lightgreen', edgecolor='black')
    plt.title(f"Sampling Distribution (n={size})")
    plt.xlabel("Sample Mean")
    plt.ylabel("Frequency")

plt.tight_layout()
plt.show()