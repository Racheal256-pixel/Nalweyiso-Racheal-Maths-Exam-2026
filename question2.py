#Question Two: (10 marks)
#A company observes that the daily number of customer arrivals follows a Poisson 
#distribution with an average of 5 customers per day.


import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

# Parameters
lam = 5             # λ = average customers per day
num_samples = 1000  # Number of samples


# (i) Generate Poisson samples
samples = np.random.poisson(lam, num_samples)


# (ii) Compute mean and variance
sample_mean = np.mean(samples)
sample_variance = np.var(samples)
print(f"Sample Mean: {sample_mean:.2f}")
print(f"Sample Variance: {sample_variance:.2f}")


# (iii) Plot histogram with theoretical PMF
plt.figure(figsize=(8,5))
plt.hist(samples, bins=range(0, max(samples)+2), density=True, alpha=0.7, color='steelblue', edgecolor='black')
x = range(0, max(samples)+1)
plt.plot(x, poisson.pmf(x, lam), 'ro-', label='Theoretical PMF')
plt.xlabel('Number of Customers')
plt.ylabel('Probability')
plt.title(f'Poisson Distribution (λ = {lam})')
plt.legend()
plt.show()
