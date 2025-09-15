import numpy as np

n = 10  # number of trials
p = [0.2, 0.5, 0.3]  # probabilities
samples = np.random.multinomial(n, p, size=5)

print(samples.ndim)  # each row is a trial of 10 experiments

from scipy.stats import multinomial

n = 10
p = [0.2, 0.5, 0.3]
x = [2, 5, 3]  # outcome counts

prob = multinomial.pmf(x, n, p)
print("P([2,5,3]):", prob)

import matplotlib.pyplot as plt
import seaborn as sns

n = 10
p = [0.2, 0.5, 0.3]

# simulate 1000 experiments
samples = np.random.multinomial(n, p, size=1000)

# focus on one category (e.g., category 1 counts)
sns.histplot(samples[:, 0], bins=11, color="skyblue")
plt.xlabel("Counts of Category 1")
plt.ylabel("Frequency")
plt.title("Multinomial Distribution Simulation (n=10, p=[0.2,0.5,0.3])")
plt.show()
