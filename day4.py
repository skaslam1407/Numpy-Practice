'''
A Binomial Distribution is a discrete probability distribution that models 
the number of successes in a fixed number of independent Bernoulli trials (yes/no experiments).



'''

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = {
  "normal": random.normal(loc=50, scale=5, size=1000),
  "binomial": random.binomial(n=100, p=0.5, size=1000)
}

sns.displot(data, kind="kde")

plt.show()