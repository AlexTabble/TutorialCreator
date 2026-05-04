import numpy as np
from scipy import stats

from tutorialcreator import select_tutorial
from tutorialcreator.loader import Loader


meta = select_tutorial(module="STSM3714", tutorial="tutorial_2")
Loader.set_seed(20)

meta.tut.preview()

sample = np.array([8,9,6,13,11,8,12,5,4,14])
alpha = 0.05

sample_var = np.var(sample,ddof=1)

sample_var

std_err = np.sqrt(sample_var) / np.sqrt(len(sample))

std_err

t_calc = (5-np.mean(sample)) / std_err

t_calc



t_val = stats.t.ppf(1-alpha,9)

t_val

print('Reject H_0') if np.abs(t_calc) > t_val else None

