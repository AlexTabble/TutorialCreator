import math
from pathlib import Path
import numpy as np

from scipy.stats import chi2, nbinom, norm
from sympy import (
    Integer,
    Rational,
    integrate,
    latex,
    ln,
    oo,
    pi,
    simplify,
    solve,
    symbols,
    sympify,
)

from tutorialcreator.question import Loader
from tutorialcreator.tutorial import Tutorial
from tutorialcreator.tutorialconfig import TutorialConfig

tut2_conf = TutorialConfig(
    config_path=Path("tutorial_code")/"tutorial_2"/"config.yaml",
    header_template_path="tut_header.tex",
)

tut2 = Tutorial(
    name="Tutorial_2", output_dir=Path("generated_tutorials")/"tutorial_2", config=tut2_conf
)

np.random.seed(tut2_conf.get_tutorial_metadata()['seed'])


class Q1Loader(Loader):
    def compute(self, params):

        self.x = symbols("x")

        return {"b_a": self.b_a(params)}

    def b_a(self, params):
        return int(params["beta_coeff"]) / int(params["alpha_coeff"])


class Q2Loader(Loader):

    def __init__(self):
        self.x = symbols("x")
        self.theta_0 = np.random.randint(1, 3)
        self.theta_1 = self.theta_0 + 1

    def compute(self, params):
        return {
            'theta_0' : self.theta_0,
            'theta_1' : self.theta_1,
            "lr_num": latex(self.lr_num(params)),
            "lr_denom": latex(self.lr_denom(params)),
            "lr_simp": latex(self.lr_simp(params)),
            "b1_alpha": latex(self.b1_alpha(params)),
            'b1_alpha_eval' : self.b1_alpha_eval(params),
            "b1_beta": latex(self.b1_beta(params)),
            'b1_beta_eval': self.b1_beta_eval(params),
            "b1_power": latex(self.b1_power(params))
        }

    def lr_num(self, params):
        t = Integer(self.theta_0)  # force symbolic integer

        expr = (t * 2**t) / self.x ** (t + 1)
        return simplify(expr)

    def lr_denom(self, params):
        t = sympify(self.theta_1)  # safe for int / float / Symbol

        expr = (t * 2**t) / self.x ** (t + 1)
        return simplify(expr)

    def lr_simp(self, params):

        b, a = symbols("b a")

        expr = self.lr_num(params) / self.lr_denom(params) - b / a
        solved = solve(expr, self.x)[0]

        return solved

    def b1_alpha_eval(self, params):
        x = symbols('x')

        theta = self.theta_0
        antiderivative = -2**theta / x**theta

        return (
            r"\left[" +
            latex(antiderivative) +
            r"\right]_" +
            "{ 3a/b}" +
            r"^{\infty}"
        )


    def b1_alpha(self, params):
        a = symbols("a", real=True)
        b = symbols("b", real=True)

        lower_bound = 3 * a / b

        solved = integrate(self.lr_num(params), (self.x, lower_bound, oo))
        return simplify(solved)

    def b1_beta_eval(self,params):
        x = symbols('x')

        theta = self.theta_1
        antiderivative = -2**theta / x**theta

        return (
            r"\left[" +
            latex(antiderivative) +
            r"\right]_" +
            "{" + str(theta) + "}" +
            "^{3a/b}"
        )

    def b1_beta(self, params):
        a = symbols("a", real=True)
        b = symbols("b", real=True)

        upper_bound = 3 * a / b
        lower_bound = self.theta_1

        solved = integrate(self.lr_denom(params), (self.x, lower_bound, upper_bound))
        return simplify(solved)


    def b1_power(self, params):
        return 1 - self.b1_beta(params)


# l = Q2Loader()
# p = tut2_conf.get_question_params('Q2')
#
# l.compute(p)
#
class Q3Loader(Loader):

    def __init__(self):
        self.sigma_1 = np.random.choice([1,2,3])
        self.sigma_2 = self.sigma_1 + np.random.choice([1,2,3])
        self.n = np.random.randint(7,16)
    
    def compute(self, params=None):
        return {
            'sigma_1' : self.sigma_1,
            'sigma_2' : self.sigma_2,
            'n' : self.n,
            "two_power": latex(self.two_power()),
            "exp_power": latex(self.exp_power()),
            "final_expr": latex(self.final_expr()).replace("log", "ln"),
            "chi_val": round(self.chi_val(), 3),
            "two_chi_val": round(self.sigma_1 * self.chi_val(), 3),
            "div_chi": round(self.div_chi(), 3),
            "chi_dist": round(self.chi_dist(), 3),
        }

    def two_power(self):
        n = symbols("n")
        expr = (2 * pi * self.sigma_1) ** (-n / 2) / (
            2 * pi * self.sigma_2
        ) ** (-n / 2)
        return simplify(expr)

    def exp_power(self):
        sigma_1 = self.sigma_1
        sigma_2 = self.sigma_2

        expr = Rational(-1, 2) * (1 / sigma_1 - 1 / sigma_2)

        return simplify(expr)

    def final_expr(self):
        k, n = symbols("k n")
        return self.exp_power() * ln(k / self.two_power())

    def chi_val(self):
        return chi2.ppf(0.95, self.n)

    def div_chi(self):
        return self.sigma_1 * self.chi_val() / self.sigma_2

    def chi_dist(self):
        return chi2.cdf(self.div_chi(), self.n)


class Q4Loader(Loader):
    def __init__(self):
        lambda_0 = np.random.uniform(low=0.48,high=0.52)
        self.lambda0 = round(lambda_0,2)
        lambda_1 = np.random.uniform(low=0.18,high=0.22)
        self.lambda1 = round(lambda_1,2)
        self.beta_coeff = np.random.randint(95,105)
        
    def compute(self, p):
        self.lambda0_conj = 1 - self.lambda0
        self.lambda1_conj = round(1 -self.lambda1, 2)
        self.n = p['n']

        return {
            'lambda0' : self.lambda0,
            'lambda1' : self.lambda1,
            'beta_coeff' : self.beta_coeff,
            "lambda0_conj": self.lambda0_conj,
            "lambda1_conj": self.lambda1_conj,
            "first_coeff": round(self.first_coeff(), 5),
            "conj_lambda_base": round(self.conj_lambda_base(), 5),
            "sum_xi_val": round(self.sum_xi_val(), 4),
            "alpha_val": round(self.alpha_val(), 4),
            "beta_val": round(self.beta_val(), 4),
            "final_ans": round(self.final_ans(p), 4),
        }

    def first_coeff(self):
        return (self.lambda0 ** self.n) / (self.lambda1 ** self.n)

    def conj_lambda_base(self):
        return self.lambda0_conj / self.lambda1_conj

    def sum_xi_val(self):
        return ln(self.beta_coeff / self.first_coeff()) / ln(self.conj_lambda_base())

    def beta_val(self):
        return nbinom.cdf(1, self.n, self.lambda1)

    def alpha_val(self):
        return 1 - nbinom.cdf(1, self.n, self.lambda0)

    def final_ans(self, p):
        return p["alpha_coeff"] * self.alpha_val() + self.beta_coeff * self.beta_val()


class Q5Loader:
    def __init__(self):
        self.mu1 = np.random.randint(1,3)
        self.mu0 = - self.mu1

    def compute(self, p):

        alphas = [0.1,0.05,0.025,0.02,0.01,0.005]
        sig_a, sig_b, sig_c = np.random.choice(alphas, size=3,replace=True)
        n_a, n_b, n_c = np.random.randint(10,30,size=3)

        cdf_a = self.cdf_val(n_a, sig_a)
        cdf_b = self.cdf_val(n_b, sig_b)
        cdf_c = self.cdf_val(n_c, sig_c)

        comp = {
            'n_a' : n_a,
            'n_b' : n_b,
            'n_c' : n_c,
            'sig_a' : sig_a,
            'sig_b' : sig_b,
            'sig_c' : sig_c,
            'mu1' : self.mu1,
            'mu0' : self.mu0,
            "tsigma2": round(self.tsigma2(p), 4),
            "n_num": round(self.n_num(p), 4),
            "x_coeff": round(self.x_coeff(), 4),
            "cdf_a": round(cdf_a, 6),
            "cdf_b": round(cdf_b, 6),
            "cdf_c": round(cdf_c, 6),
        }
        print(comp)
        return comp

    def tsigma2(self, p):
        return 2 * p["sigma2"]

    def x_coeff(self):
        return -self.mu0 * 4

    def n_num(self, p):
        return self.tsigma2(p) / self.x_coeff()

    def cdf_val(self, n, alpha):
        return norm.cdf(norm.ppf(1 - alpha) - math.sqrt(n))

TUT_ROOT = Path("tutorial_2")

questions = [
    ("Q1", TUT_ROOT / "q1_mpt.md", TUT_ROOT / "q1_mpt_memo.md", Q1Loader()),
    ("Q2", TUT_ROOT / "q2_mpt.md", TUT_ROOT / "q2_mpt_memo.md", Q2Loader()),
    ("Q3", TUT_ROOT / "q3_mpt.md", TUT_ROOT / "q3_mpt_memo.md", Q3Loader()),
    ("Q4", TUT_ROOT / "q4_mpt.md", TUT_ROOT / "q4_mpt_memo.md", Q4Loader()),
    ("Q5", TUT_ROOT / "q5_mpt.md", TUT_ROOT / "q5_mpt_memo.md", Q5Loader()),
]

tut2.add_questions(questions)
# tut2.render()
# tut2.render_docx()
tut2.preview()
