from numpy import random
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#rn = random.randint(100)
# rn = random.rand()

# print(rn)

# x=random.randint(100, size=(1,2,4))

# print(x)


# x = random.rand(5)

# print(type(x))



# x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(100))

# print(x)


arr = np.array([7,8,9,6,1,2,11,4])
# random.shuffle(arr)
# print((arr))


# print(random.permutation(arr))
# print(arr)


# sns.displot(arr)
# plt.show()

#nd = random.normal(size=(100),kind="kde")
#print(nd)

# sns.displot(random.normal(size=1000), kind="kde")
# plt.show()

# x =random.binomial(n=10,p=0.5,size=1000)
# print(x)
# sns.displot(x)
# plt.show()

# from scipy.stats import binom

# n = 10   # number of trials
# p = 0.5  # probability of success
# k = 6    # number of successes

# # Probability of exactly 6 successes
# prob = binom.pmf(k, n, p)
# print("P(X=6):", prob)

# # Probability of 0–6 successes (CDF)
# cdf = binom.cdf(6, n, p)
# print("P(X <= 6):", cdf)



from scipy.stats import binom

n, p = 10, 0.5
x = range(0, n+1)
y = binom.pmf(x, n, p)

sns.barplot(x=x, y=y, color="skyblue")
plt.xlabel("Number of Successes (k)")
plt.ylabel("Probability")
plt.title("Binomial Distribution (n=10, p=0.5)")
plt.show()




