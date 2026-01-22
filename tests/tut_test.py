import numpy as np
from sympy import Symbol, integrate, latex, parse_expr

from tutorialcreator.question import Loader, Question
from tutorialcreator.tutorial import Tutorial
from tutorialcreator.tutorialconfig import TutorialConfig


class MLE_Loader(Loader):
    def compute(self, params):
        rng = np.random.default_rng(params["seed"])
        data = rng.normal(
            loc=params["mu_true"], scale=params["sigma_true"], size=params["n"]
        )

        mu_hat = float(data.mean())

        return {
            "data": data,
            "mu_hat": f"{mu_hat:.4f}",
            "data_latex": ", ".join(f"{x:.2f}" for x in data[:10]) + ", \\dots",
        }


class Integrate_Loader(Loader):

    def compute(self, params):
        results = []

        for i in (1, 2, 3):
            expr_str = params[f"expression_{i}"]
            var_str = params[f"with_respect_to_{i}"]

            expr = self._parse_expression(expr_str)
            integral = self._integrate(expr, var_str)

            results.append(
                {
                    "expression_latex": latex(expr),
                    "variable": var_str,
                    "integral_latex": latex(integral),
                }
            )

        return {"integrals": results}

    def _parse_expression(self, expr: str):
        return parse_expr(expr, evaluate=True)

    def _integrate(self, expr, symbol):
        return integrate(expr, Symbol(symbol))


p = {
    'seed':42,
    'mu_true': 2,
    'sigma_true':3.3,
    'n': 10
}

mle = MLE_Loader()
mle.compute(p)

# conf = TutorialConfig("tests/test.yaml", 'tut_header.tex')
#
# tut = Tutorial(name="Tutorial_Test", output_dir="test_output_dir", config=conf)
#
#
# questions = [
#     ("Q1", "q1_mle.md", "q1_mle_memo.md", MLE_Loader()),
#     ("Q2", "q2_loglik.md", "q2_loglik_memo.md",MLE_Loader()),
#     ("Q3", "q3_bias.md", "q3_bias_memo.md",MLE_Loader()),
#     ("Q4", "q4_variance.md", "q4_variance_memo.md",MLE_Loader()),
#     ("Q5", "q5_consistency.md", "q5_consistency_memo.md",MLE_Loader()),
#     ("Q6", "q6_integral_test.md", "q6_integral_test_memo.md",Integrate_Loader()),
# ]
#
# tut.add_questions(questions)
# tut.preview()
