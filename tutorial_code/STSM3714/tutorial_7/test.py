import numpy as np
import pandas as pd
from scipy.stats import chi2

# observed = np.random.randint(low=100, high=300, size=(3, 3))

alpha=0.01

observed= np.array([
    [100, 240, 200],
    [150, 320, 300],
    [130, 200, 260],
])


def template_df(matrix) -> pd.DataFrame:

    return pd.DataFrame(
        data=matrix,
        columns=["Dull", "Intelligent", "Very Capable"],
        index=["Very Well Clother", "Well Clothed", "Poorly Clothed"],
    )


observed_df = template_df(observed)

print(observed_df.to_markdown())

col_sums = observed.sum(axis=1).reshape((-1, 1))
row_sums = observed.sum(axis=0)

print(col_sums)
print(row_sums)

observed

intermediary_df = observed_df.copy()

intermediary_df["$N_i$"] = row_sums
intermediary_df.loc["$N_j$"] = intermediary_df.sum(axis=0)

print(intermediary_df.to_markdown())

observed

expected = np.int64((col_sums*row_sums ) / observed.sum())

gof = observed * np.log(observed / expected)
gof_sum = gof.sum()

print(template_df(gof).to_markdown())

q4 = 2 * gof_sum

chi_val = chi2.ppf(1-alpha,4)

print(q4)
print(chi_val)
