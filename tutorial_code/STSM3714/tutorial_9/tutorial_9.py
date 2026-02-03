from pathlib import Path

import numpy as np
from scipy import stats
from sympy import Rational

from tutorialcreator import Loader, Tutorial, TutorialConfig

conf = TutorialConfig(
    config_path=Path("tutorial_code")/'STSM3714'/"tutorial_9"/"config.yaml",
    header_template_path="tut_header.tex",
)

tut = Tutorial(
    name="tutorial_9", output_dir="generated_tutorials/tutorial_9", config=conf
)

np.random.seed(conf.get_tutorial_metadata()['seed'])


class Q1Loader(Loader):
    def compute(self, p):

        # RANDOMIZED VALS
        # ------
        confidence_level = np.random.choice([90, 95, 99])
        ci_length = np.random.choice([Rational(1, 3), Rational(1, 4), Rational(1, 2)])
        # -----

        denominator = ci_length.denominator
        alpha = (100 - confidence_level) / 100
        z_score = stats.norm.ppf(1 - alpha / 2)
        z_coeff = 2 * denominator
        z_coeff_sq = z_coeff**2
        n_ans = z_coeff_sq * z_score**2
        n_ans_int = np.ceil(n_ans)

        return {
            "confidence_level": confidence_level,
            "ci_length": ci_length,
            "denominator": denominator,
            "alpha": alpha,
            "z_score": z_score,
            "z_coeff": z_coeff,
            "z_coeff_sq": z_coeff_sq,
            "n_ans": n_ans,
            "n_ans_int": n_ans_int,
        }


class Q2Loader(Loader):
    def compute(self, p):

        # RANDOMIZED VALS
        # ------
        data_list = np.array([320, 210, 260, 2890, 255])
        data_list += np.random.randint(-5,5, size=5)
        data_list = data_list.tolist()
        confidence_level = np.random.choice([90,95])
        percentile = np.random.choice([1,5,10])
        # ------

        alpha = (100 - confidence_level) / 100
        mu = np.mean(np.array(data_list))
        n = len(data_list)
        s = np.sqrt(np.var(np.array(data_list), ddof=1))
        alpha_perc = (100 - percentile) / 100

        t = stats.t.ppf(1 - alpha / 2, 4)
        mu_lb = mu - t * (s / np.sqrt(n))
        mu_ub = mu + t * (s / np.sqrt(n))

        b_ans = mu + stats.t.ppf(1 - alpha_perc / 2, 4) * (2 / np.sqrt(n))

        chi_alpha_lb = 1 - alpha / 2
        chi_alpha_ub = alpha / 2
        ns = (n - 1) * s**2
        var_lb = ns / stats.chi2.ppf(chi_alpha_lb, 4)
        var_ub = ns / stats.chi2.ppf(chi_alpha_ub, 4)
        std_lb = np.sqrt(var_lb)
        std_ub = np.sqrt(var_ub)

        return {
            "data_list": data_list,
            "data": ",".join([str(n) for n in data_list]),
            "confidence_level": confidence_level,
            "percentile": percentile,
            "alpha": alpha,
            "s": s,
            "n": n,
            "mu_lb": mu_lb,
            "mu_ub": mu_ub,
            "alpha_perc": alpha_perc,
            "b_ans": b_ans,
            "chi_alpha_lb": chi_alpha_lb,
            "chi_alpha_ub": chi_alpha_ub,
            "ns": ns,
            "var_lb": var_lb,
            "var_ub": var_ub,
            "std_lb": std_lb,
            "std_ub": std_ub,
        }


class Q3Loader(Loader):
    def compute(self, p):

        # RANDOMIZED VALS
        # ------
        yield_data = {
            "A": np.array([85, 86, 55, 94, 85, 92, 78, 75]),
            "B": np.array([81, 78, 59, 92, 78, 85, 76, 68]),
        }
        yield_data['A'] += np.random.randint(-3,3,8)
        yield_data['B'] += np.random.randint(-3,3,8)
        confidence_level = np.random.choice([95,90])
        n = 8
        # ------

        alpha = (100 - confidence_level) / 100
        sig = 1 - alpha / 2
        d = np.array(yield_data["A"]) - np.array(yield_data["B"])
        d_mean = np.mean(d)
        d_s = np.sqrt(np.var(d, ddof=1))
        mud_lb = d_mean - stats.t.ppf(sig, 7) * (d_s / np.sqrt(n))
        mud_ub = d_mean + stats.t.ppf(sig, 7) * (d_s / np.sqrt(n))

        return {
            "yield_data": yield_data,
            "confidence_level": confidence_level,
            "sig": sig,
            "d": ",".join([str(a) for a in d.tolist()]),
            "dm": d_mean,
            "s": d_s,
            "mud_lb": mud_lb,
            "mud_ub": mud_ub,
        }


class Q4Loader(Loader):
    def compute(self, p):

        # RANDOMIZED VALS
        # ------
        num_measurements = np.random.randint(12,20)
        true_length = np.random.randint(12,20)
        mean_length = num_measurements
        confidence_level = np.random.choice([90,95,99])
        # ------

        alpha = (100 - confidence_level) / 100
        sig = 1 - alpha

        mu_lb = mean_length - stats.norm.ppf(1 - alpha / 2) * (
            1 / np.sqrt(num_measurements)
        )
        mu_ub = mean_length + stats.norm.ppf(1 - alpha / 2) * (
            1 / np.sqrt(num_measurements)
        )
        return {
            "num_measurements": num_measurements,
            "true_length": true_length,
            "mean_length": mean_length,
            "confidence_level": confidence_level,
            "mu_lb": mu_lb**2,
            "mu_ub": mu_ub**2,
            "sig": sig,
        }


class Q5Loader(Loader):
    def compute(self, p):
        return {}


class Q6Loader(Loader):

    def compute(self, p):

        # RANDOMIZED VALS
        # ------
        poisson_data = np.array([0, 1, 0, 2]) + np.random.randint(0,2,size=4)
        poisson_data = poisson_data.tolist()
        confidence_level = np.random.choice([90,95,99])
        # ------

        alpha = (100 - confidence_level) / 100

        sig = 1 - alpha

        y0 = np.sum(poisson_data)
        two_y0 = 2 * y0
        two_y0p1 = 2 * (y0 + 1)

        lb = 1 / 8 * stats.chi2.ppf(alpha / 2, two_y0)
        ub = 1 / 8 * stats.chi2.ppf(1 - alpha / 2, two_y0p1)

        # Not sure if this can be close to table approximation
        mu_grid = np.linspace(1e-6, 20, 200_000)

        alpha_over_2 = alpha / 2

        cdf_vals = stats.poisson.cdf(y0, mu_grid)
        idx = np.argmin(np.abs(cdf_vals - alpha_over_2))

        n_lambda_lower = mu_grid[idx]
        p_lower = cdf_vals[idx]

        cdf_vals_upper = stats.poisson.cdf(y0 - 1, mu_grid)
        idx = np.argmin(np.abs(cdf_vals_upper - (1 - alpha_over_2)))

        n_lambda_upper = mu_grid[idx]
        p_upper = cdf_vals_upper[idx]

        achieved_conf = p_upper - p_lower

        lambda_lower = n_lambda_lower / 4
        lambda_upper = n_lambda_upper / 4

        return {
            "poisson_data": poisson_data,
            "confidence_level": confidence_level,
            "sig": sig,
            "two_y0": two_y0,
            "two_y0p1": two_y0p1,
            "lb": lb,
            "ub": ub,
            "y0": y0,
            "one_minus_alpha_over_2": 1 - alpha_over_2,
            "alpha_over_2": alpha_over_2,
            "n_lambda_upper": np.round(n_lambda_lower),
            "n_lambda_lower": np.round(n_lambda_upper, 1),
            "p_lower": np.round(p_lower, 4),
            "p_upper": np.round(p_upper, 4),
            "achieved_conf": np.round(achieved_conf, 10),
            "lambda_upper": np.round(lambda_lower),
            "lambda_lower": np.round(lambda_upper, 1),
        }


class Q7Loader(Loader):

    def compute(self, p):

        # RANDOMIZED VALS
        # ------
        num_successes = 7
        num_trials = 10
        alpha = 0.1
        # ------

        p = num_successes / num_trials
        one_min_p = 1 - p
        one_min_2p = 1 - 2 * p
        n = num_trials
        z_score = stats.norm.ppf(1 - alpha / 2)

        ans = 2 * z_score * np.sqrt((p * one_min_p * one_min_2p**2) / n)

        return {
            "num_successes": num_successes,
            "num_trials": num_trials,
            "alpha": alpha,
            "p": np.round(p, 2),
            "one_min_p": np.round(one_min_p, 2),
            "one_min_2p": np.round(one_min_2p, 2),
            "n": n,
            "z_score": np.round(z_score, 5),
            "ans": np.round(ans, 5),
        }


TUT_ROOT = Path("tutorial_9")

questions = [
    ("Q1", TUT_ROOT / "normal_dist.md", TUT_ROOT / "normal_dist_memo.md", Q1Loader()),
    ("Q2", TUT_ROOT / "rope.md", TUT_ROOT / "rope_memo.md", Q2Loader()),
    ("Q3", TUT_ROOT / "farming.md", TUT_ROOT / "farming_memo.md", Q3Loader()),
    ("Q4", TUT_ROOT / "fields.md", TUT_ROOT / "fields_memo.md", Q4Loader()),
    (
        "Q5",
        TUT_ROOT / "pivotal_quantity.md",
        TUT_ROOT / "pivotal_quantity_memo.md",
        Q5Loader(),
    ),
    ("Q6", TUT_ROOT / "poisson.md", TUT_ROOT / "poisson_memo.md", Q6Loader()),
    ("Q7", TUT_ROOT / "bernoulli.md", TUT_ROOT / "bernoulli_memo.md", Q7Loader()),
]

tut.add_questions(questions)
tut.preview()
