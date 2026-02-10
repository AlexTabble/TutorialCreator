import math
from pathlib import Path

import numpy as np
from scipy.stats import norm
from sympy import Rational, integrate, latex, parse_expr, simplify, solve, symbols

from tutorialcreator.question import Loader
from tutorialcreator.tutorial import Tutorial
from tutorialcreator.tutorialconfig import TutorialConfig

tut_one_conf = TutorialConfig(
    config_path=Path("tutorial_code") / 'STSM3714'/"tutorial_1" / "config.yaml",
    header_template_path="tut_header.tex",
)

tut_one = Tutorial(
    name="Tutorial_1",
    output_dir=Path("generated_tutorials") / "tutorial_1",
    config=tut_one_conf,
)

np.random.seed(tut_one_conf.get_tutorial_metadata()["seed"])


class Q1Loader(Loader):

    def __init__(self):
        self.n = np.random.randint(16, 36)

        self.hvalue = np.random.randint(2, 5)

        mu_b = 1.6 - np.round(np.random.uniform(0.1, 0.5), 1)
        self.mu_b = np.float32(mu_b)

        mu_c = 2.2 + np.round(np.random.uniform(0.1, 0.5), 1)
        self.mu_c = np.float32(mu_c)

        self.crit_region = -np.round(np.random.uniform(0.2, 0.3), 2)

    def compute(self, params):

        return {
            "n": self.n,
            "hvalue": self.hvalue,
            "mu_b": self.mu_b,
            "mu_c": self.mu_c,
            "crit_region": self.crit_region,
            "sqrt_n": round(math.sqrt(self.n), 3),
            "sqrt_variance": round(math.sqrt(params["variance"]), 3),
            "x_divdom": round(self.xdivdom(params), 3),
            "mu_coeff": round(self.mu_coeff(params), 3),
            "mu_b_input": round(self.mu_b_input(params), 3),
            "b_ans": round(self.b_ans(params), 3),
            "mu_c_input": round(self.mu_c_input(params), 3),
            "c_ans": round(self.c_ans(params), 3),
        }

    def xdivdom(self, params):
        sqrt_n = math.sqrt(self.n)
        sqrt_v = math.sqrt(params["variance"])
        eq = params["x_crit"] / (sqrt_v / sqrt_n)
        return eq

    def mu_coeff(self, params):
        sqrt_n = math.sqrt(self.n)
        sqrt_v = math.sqrt(params["variance"])
        return -1 / (sqrt_v / sqrt_n)

    def mu_b_input(self, params):
        return self.xdivdom(params) + self.mu_coeff(params) * self.mu_b

    def b_ans(self, params):
        return 1 - norm.cdf(self.mu_b_input(params))

    def mu_c_input(self, params):
        return self.xdivdom(params) + self.mu_coeff(params) * self.mu_c

    def c_ans(self, params):
        return 1 - norm.cdf(self.mu_c_input(params))


class Q2Loader(Loader):

    def compute(self, params):

        htest_uniform = np.random.randint(2, 5)
        yn_crit_reg = 2.8 - np.random.uniform(0.1, 0.5)

        return {"htest_uniform": htest_uniform, "yn_crit_reg": round(yn_crit_reg, 1)}


class Q3Loader(Loader):

    def compute(self, params):
        hvalue = np.random.randint(2, 5)
        y_crit = 2.6 - np.random.uniform(0.1, 0.5)

        return {"hvalue": hvalue, "y_crit": round(y_crit, 1)}

    def latex_pdf(self, params) -> str:
        x = symbols("x")
        theta = symbols("theta")

        expr = parse_expr(params["pdf"], local_dict={"x": x, "theta": theta})

        return latex(expr, symbol_names={"theta": r"theta"})


class Q4Loader(Loader):

    def __init__(self):
        self.theta_1 = np.random.randint(1, 4)
        self.alpha_coeff = np.random.randint(1, 5)
        self.beta_coeff = np.random.randint(1, 5)
        self.alpha_max = round(np.random.uniform(0.05, 0.35), 1)

    def compute(self, params):

        return {
            "theta_1": self.theta_1,
            "alpha_coeff": self.alpha_coeff,
            "beta_coeff": self.beta_coeff,
            "alpha_max": self.alpha_max,
            "lr_denom": latex(self.get_lr_denom(params)),
            "lr_result": latex(round(self.get_lr_result(params), 3)),
            "alpha_val": round(self.get_alpha_val(params), 3),
            "beta_val": round(self.get_beta_val(params), 3),
            "error_result": round(self.get_error_result(params), 3),
            "simp_lr": latex(self.get_simplified_lr_denom(params)),
            "alpha_charlie": round(self.get_alpha_charlie(params), 3),
            "beta_charlie": round(self.get_beta_charlie(params), 3),
            "mpt_result": round(1 - self.get_beta_charlie(params), 3),
        }

    def get_lr_denom(self, params) -> str:
        theta_1 = self.theta_1

        theta_coeff = params["theta_coeff"]
        expr = parse_expr(f"{theta_coeff}*{theta_1}*x+1-{theta_1}")
        lr_denom = simplify(expr)
        return lr_denom

    def get_lr_result(self, params) -> int:
        alpha = self.alpha_coeff
        beta = self.beta_coeff

        lr_denom = self.get_lr_denom(params)
        x = list(lr_denom.free_symbols)[0]

        expr = 1 / (lr_denom) - Rational(beta, alpha)

        solved = solve(expr, x)

        return solved[0]

    def get_alpha_val(self, params):
        return 1 - self.get_lr_result(params)

    def get_beta_val(self, params):
        lr_expr = self.get_lr_denom(params)
        x = symbols("x")

        beta_val = integrate(lr_expr, (x, 0, self.get_lr_result(params)))
        return beta_val

    def get_error_result(self, params):
        alpha_coef = self.alpha_coeff
        beta_coef = self.beta_coeff
        alpha_val = self.get_alpha_val(params)
        beta_val = self.get_beta_val(params)
        expr = parse_expr(f"{alpha_coef}*{alpha_val}+{beta_coef}*{beta_val}")
        return simplify(expr)

    def get_simplified_lr_denom(self, params):
        lr_denom = self.get_lr_denom(params)
        k = symbols("k", real=True)
        x = list(lr_denom.free_symbols)[0]

        eq = 1 / k - lr_denom
        sol = solve(eq, x)
        return sol[0]

    def get_alpha_charlie(self, params):
        return 1 - self.alpha_max

    def get_beta_charlie(self, params):
        lr_denom = self.get_lr_denom(params)
        x = symbols("x")

        return integrate(lr_denom, (x, 0, self.get_alpha_charlie(params)))


TUT_ROOT = Path("tutorial_1")

questions = [
    (
        "Q1",
        TUT_ROOT / "q1_normal_dist_htest.md",
        TUT_ROOT / "q1_normal_dist_htest_memo.md",
        Q1Loader(),
    ),
    (
        "Q2",
        TUT_ROOT / "q2_powerfunc_uniform.md",
        TUT_ROOT / "q2_powerfunc_uniform_memo.md",
        Q2Loader(),
    ),
    (
        "Q3",
        TUT_ROOT / "q3_powerfunc_dist.md",
        TUT_ROOT / "q3_powerfunc_dist_memo.md",
        Q3Loader(),
    ),
    ("Q4", TUT_ROOT / "q4_density.md", TUT_ROOT / "q4_density_memo.md", Q4Loader()),
]

tut_one.add_questions(questions)
# tut_one.render()
# tut_one.render_docx()
tut_one.preview()
