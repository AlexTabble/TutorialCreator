from tutorialcreator.loader import Loader
from tutorialcreator.question import Question

from sympy import symbols, parse_expr, latex


class Q3Loader(Loader):

    def compute(self, params):
        return params

    def latex_pdf(self, params) -> str:
        x = symbols("x")
        theta = symbols("theta")

        expr = parse_expr(params["pdf"], local_dict={"x": x, "theta": theta})

        return latex(expr, symbol_names={"theta": r"theta"})


q4 = Question(
    "Q3",
    "tutorial_1/q3_powerfunc_dist.md",
    "tutorial_1/q3_powerfunc_dist_memo.md",
    Q3Loader()
)

q4.render_question()
