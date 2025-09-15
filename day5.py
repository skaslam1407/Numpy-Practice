a = 10
b = 10

print(f"Memory location: {id(a)}")
print(f"Memory location: {id(b)}")
a = 30
b = 20
print(f"Memory location: {id(a)}")
print(f"Memory location: {id(b)}")

from scipy.stats import norm

mu, sigma = 0, 1  # mean=0, std=1 (standard normal distribution)

# Probability density at x=0
pdf_value = norm.pdf(0, mu, sigma)
print("PDF at x=0:", pdf_value)

# Cumulative probability P(X <= 0)
cdf_value = norm.cdf(0, mu, sigma)
print("CDF at x=0:", cdf_value)

# Random samples
samples = norm.rvs(mu, sigma, size=10)
print("Samples:", samples)

import numpy as np

mu, sigma = 0, 1
samples = np.random.normal(mu, sigma, 1000)
print(samples[:10])  # first 10 values

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

mu, sigma = 0, 1
data = np.random.normal(mu, sigma, 1000)

sns.histplot(data, bins=30, kde=True, color="skyblue")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Normal Distribution (μ=0, σ=1)")
plt.show()


