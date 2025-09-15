from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns


ss = random.logistic(loc=1,scale=2,size=(2,3))

sns.displot(random.logistic(size=1000), kind="kde")
plt.show()

from scipy.stats import logistic

mu, s = 0, 1  # mean=0, scale=1 (standard logistic)

# PDF at x = 0
pdf_val = logistic.pdf(0, loc=mu, scale=s)
print("PDF at x=0:", pdf_val)

# CDF at x = 0
cdf_val = logistic.cdf(0, loc=mu, scale=s)
print("CDF at x=0:", cdf_val)

# Random samples
samples = logistic.rvs(loc=mu, scale=s, size=10)
print("Samples:", samples)