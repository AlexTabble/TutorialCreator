from scipy.stats import chi2
from sympy import (
    Integer,
    Rational,
    integrate,
    latex,
    ln,
    oo,
    pi,
    simplify,
    solve_univariate_inequality,
    symbols,
    sympify,
)

from tutorialcreator.question import Loader 
from tutorialcreator.tutorial import Tutorial
from tutorialcreator.tutorialconfig import TutorialConfig

tut2_conf = TutorialConfig(
    config_path="tutorial_code/tutorial_2/config.yaml",
    header_template_path="tut_header.tex",
)

tut2 = Tutorial(
    name="Tutorial_2", output_dir="generated_tutorials/tutorial_2", config=tut2_conf
)


class TempLoader(Loader):
    def compute(self, params):
        return params


class Q1Loader(Loader):
    def compute(self, params):

        return {"b_a": self.b_a(params)}

    def b_a(self, params):
        return int(params["beta_coeff"]) / int(params["alpha_coeff"])


class Q2Loader(Loader):
    def compute(self, params):
        return {
            "lr_num": latex(self.lr_num(params)),
            "lr_denom": latex(self.lr_denom(params)),
            "lr_simp": latex(self.lr_simp(params)),
            "b1_alpha": latex(self.b1_alpha(params)),
            "b1_beta": latex(self.b1_beta(params)),
            "b1_power": latex(self.b1_power(params)),
        }

    def lr_num(self, params):
        x = symbols("x", real=True)
        t = Integer(params["theta_0"])  # force symbolic integer

        expr = (t * 2**t) / x ** (t + 1)
        return simplify(expr)

    def lr_denom(self, params):
        x = symbols("x", real=True)
        t = sympify(params["theta_1"])  # safe for int / float / Symbol

        expr = (t * 2**t) / x ** (t + 1)
        return simplify(expr)

    def lr_simp(self, params):
        x = symbols("x", real=True)
        a = symbols("a", real=True, positive=True)
        b = symbols("b", real=True, positive=True)

        expr = self.lr_num(params) / self.lr_denom(params) > b / a
        solved = solve_univariate_inequality(expr, x)

        return solved.args[1]

    def b1_alpha(self, params):
        a = symbols("a", real=True)
        b = symbols("b", real=True)
        x = symbols("x", real=True)

        lower_bound = 3 * a / b

        solved = integrate(self.lr_num(params), (x, lower_bound, oo))
        return simplify(solved)

    def b1_beta(self, params):
        a = symbols("a", real=True)
        b = symbols("b", real=True)
        x = symbols("x", real=True)

        upper_bound = 3 * a / b
        lower_bound = params["theta_1"]

        solved = integrate(self.lr_denom(params), (x, lower_bound, upper_bound))
        return simplify(solved)

    def b1_power(self, params):
        1 - self.b1_beta(params)


class Q3Loader(Loader):
    def compute(self, params):
        return {
            "two_power": latex(self.two_power(params)),
            "exp_power": latex(self.exp_power(params)),
            "final_expr": latex(self.final_expr(params)),
            "chi_val": round(self.chi_val(params), 3),
            "two_chi_val": round(params["sigma_1"] * self.chi_val(params), 3),
            "div_chi": round(self.div_chi(params), 3),
            "chi_dist": round(self.chi_dist(params), 3),
        }

    def two_power(self, params):
        n = symbols("n")
        expr = (2 * pi * params["sigma_1"]) ** (-n / 2) / (
            2 * pi * params["sigma_2"]
        ) ** (-n / 2)
        return simplify(expr)

    def exp_power(self, params):
        sigma_1 = params["sigma_1"]
        sigma_2 = params["sigma_2"]

        expr = Rational(-1, 2) * (1 / sigma_1 - 1 / sigma_2)

        return simplify(expr)

    def final_expr(self, params):
        k, n = symbols("k n")
        return self.exp_power(params) * ln(k / self.two_power(params))

    def chi_val(self, params):
        return chi2.ppf(0.95, params["n"])

    def div_chi(self, params):
        return params["sigma_1"] * self.chi_val(params) / params["sigma_2"]

    def chi_dist(self, params):
        return chi2.cdf(self.div_chi(params), params["n"])


class Q4Loader(Loader):

    def compute(self, params):

        return {}


questions = [
    ("Q1", "tutorial_2/q1_mpt.md", "tutorial_2/q1_mpt_memo.md", Q1Loader()),
    ("Q2", "tutorial_2/q2_mpt.md", "tutorial_2/q2_mpt_memo.md", Q2Loader()),
    ("Q3", "tutorial_2/q3_mpt.md", "tutorial_2/q3_mpt_memo.md", Q3Loader()),
    ("Q4", "tutorial_2/q4_mpt.md", "tutorial_2/q4_mpt_memo.md", TempLoader()),
    ("Q5", "tutorial_2/q5_mpt.md", "tutorial_2/q5_mpt_memo.md", TempLoader()),
]

tut2.add_questions(questions)

tut2.preview()
