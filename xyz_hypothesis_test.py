import numpy as np
from scipy import stats

# sample data
n = 86
successes = 53   # I형 수
p0 = 0.5         # 귀무가설

phat = successes / n
se = np.sqrt(p0 * (1 - p0) / n)
z = (phat - p0) / se
p_value = 1 - stats.norm.cdf(z)

print("표본비율:", phat)
print("Z:", z)
print("p-value:", p_value)