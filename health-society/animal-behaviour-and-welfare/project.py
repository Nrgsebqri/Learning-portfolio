"""Sampling distribution and confidence intervals by simulation."""
import numpy as np
rng = np.random.default_rng(3); true_mean = 50
means = [rng.normal(true_mean, 10, 30).mean() for _ in range(2000)]
print("mean of sample means", round(float(np.mean(means)),2),
      "sd (standard error)", round(float(np.std(means)),2), "theory", round(10/np.sqrt(30),2))
sample = rng.normal(true_mean, 10, 30); m, se = sample.mean(), sample.std(ddof=1)/np.sqrt(30)
print(f"95% CI: [{m-1.96*se:.1f}, {m+1.96*se:.1f}]  (true mean {true_mean})")
