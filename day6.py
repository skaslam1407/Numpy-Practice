'''
The Poisson Distribution is a discrete probability distribution that models the number of events
 occurring in a fixed interval of time or space, given that these events:
'''

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import poisson

# lamda= 4
# sample = np.random.poisson(lamda,20)

#print(sample)

# lam = 4
# x = range(0, 15)
# y = poisson.pmf(x, lam)

# sns.barplot(x=x, y=y, color="skyblue")
# plt.xlabel("Number of Events (k)")
# plt.ylabel("Probability")
# plt.title("Poisson Distribution (λ=4)")
# plt.show()


from scipy.stats import poisson

lam = 4   # average rate
k = 6     # number of events

# Probability of exactly 6 events
prob = poisson.pmf(k, lam)
print("P(X=6):", prob)

# Cumulative probability (X <= 6)
cdf = poisson.cdf(k, lam)
print("P(X <= 6):", cdf)
