from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from tutorialcreator import Loader, Question, Tutorial, TutorialConfig

conf = TutorialConfig(
    config_path=Path("tutorial_code") / "tutorial_7" / "config.yaml",
    header_template_path="tut_header.tex",
)

tut = Tutorial(
    name="tutorial_7",
    config=conf,
    output_dir=Path("generated_tutorials") / "tutorial_7",
)

np.random.seed(conf.get_tutorial_metadata()["seed"])


class Q1Loader(Loader):

    def compute(self, p):

        days = np.array([17, 16, 19, 18, 17, 23, 30])
        days = days = np.random.randint(-3, 3, size=7)

        n = np.sum(days)
        errors_a = np.round(np.full(7, 1 / 7) * n, 4)
        errors_b = np.round(np.array([1 / 8] * 6 + [2 / 8]) * n, 4)

        alpha = np.random.choice([0.01, 0.05, 0.1])
        qa = np.sum((days - errors_a) ** 2 / errors_a)

        qb = np.sum((days - errors_b) ** 2 / errors_b)

        chi = stats.chi2.ppf(1 - alpha, 6)

        dec1 = "Reject $H_0$" if qa > chi else "Do not reject $H_0$"
        dec2 = "Reject $H_0$" if qb > chi else "Do not reject $H_0$"

        sig_perc = alpha * 100

        s1 = "can" if qa > chi else "cannot"
        s2 = "can" if qb > chi else "cannot"

        return {
            "days": days,
            "significance": alpha,
            "errors_a": errors_a.tolist(),
            "errors_b": errors_b.tolist(),
            "Qa": round(qa, 4),
            "Qb": round(qb, 4),
            "sig": 1 - alpha,
            "chi": round(chi, 5),
            "sig_perc": sig_perc,
            "decision_a": dec1,
            "decision_b": dec2,
            "can_or_not_1": s1,
            "can_or_not_2": s2,
        }


class Q2Loader(Loader):
    def compute(self, p=None):

        obs = [
            34 + np.random.randint(-2, 2),
            10 + np.random.randint(-2, 2),
            20 + np.random.randint(-2, 2),
        ]

        exp_ratio = [9, 3, 4]

        n = np.sum(obs)

        exp = (np.array(exp_ratio) / 16) * n

        alpha = np.random.choice([0.1, 0.05, 0.01])

        q2 = 2 * np.sum(np.array(obs) * np.log(np.array(obs) / exp))

        exp = exp.tolist()

        chi_tab = stats.chi2.ppf(1 - alpha, 2)

        decision = "Reject $H_0$" if q2 > chi_tab else "Do not reject $H_0$"
        sentence = "sufficient" if q2 > chi_tab else "insufficient"

        return {
            "O": {"r": obs[0], "b": obs[1], "w": obs[2]},
            "ratio": {"r": exp_ratio[0], "b": exp_ratio[1], "w": exp_ratio[2]},
            "E": {"r": exp[0], "b": exp[1], "w": exp[2]},
            "sig": alpha,
            "chi_sig": 1 - alpha,
            "sig_perc": alpha * 100,
            "q2": round(q2, 4),
            "chi_tab": round(chi_tab, 4),
            "decision": decision,
            "sentence": sentence,
            "n": n,
        }


class Q3Loader(Loader):

    def compute(self, p=None):

        alpha = np.random.choice([0.01, 0.05, 0.1])
        observed = np.array(
            [
                [100, 240, 200],
                [150, 320, 300],
                [130, 200, 260],
            ]
        )
        observed = observed + np.random.randint(-10, 10, size=9).reshape((-3, 3))
        n = observed.sum()

        col_sums = observed.sum(axis=1).reshape((-1, 1))
        row_sums = observed.sum(axis=0)

        observed = self.template_df(observed)

        counts = observed.copy()
        counts["$N_i$"] = row_sums
        counts.loc["$N_j$"] = counts.sum(axis=0)

        expected = np.int64(col_sums * row_sums) / n

        chi = observed.to_numpy() * np.log(observed.to_numpy() / expected)
        table_sum = chi.sum()
        calc_val = 2 * table_sum

        chi_crit = stats.chi2.ppf(1 - alpha, 4)

        decision = "Reject $H_0$" if calc_val > chi_crit else "Do not reject $H_0$"
        suff = "insufficient" if calc_val > chi_crit else "sufficient"

        return {
            "n": n,
            "sig": alpha * 100,
            "alpha": alpha,
            "alpha_cong": 1 - alpha,
            "data_table": observed.to_markdown(),
            "counts_table": counts.to_markdown(),
            "expected": self.template_df(expected).to_markdown(),
            "chi_table": self.template_df(chi).to_markdown(),
            "table_sum": chi.sum(),
            "calc_val": calc_val,
            "chi_crit": chi_crit,
            "decision": decision,
            "suff": suff,
        }

    def template_df(self, matrix) -> pd.DataFrame:

        return pd.DataFrame(
            data=matrix,
            columns=["Dull", "Intelligent", "Very Capable"],
            index=["Very Well Clother", "Well Clothed", "Poorly Clothed"],
        )


TUT_ROOT = Path("tutorial_7")
q1 = Question(
    id="Q1",
    question_template_path=TUT_ROOT / "car_accidents.md",
    memo_template_path=TUT_ROOT / "car_accidents_memo.md",
    loader=Q1Loader(),
)

q2 = Question(
    id="Q2",
    question_template_path=TUT_ROOT / "guinea_pigs.md",
    memo_template_path=TUT_ROOT / "guinea_pigs_memo.md",
    loader=Q2Loader(),
)

q3 = Question(
    id="Q3",
    question_template_path=TUT_ROOT / "intelligence.md",
    memo_template_path=TUT_ROOT / "intelligence_memo.md",
    loader=Q3Loader(),
)

tut.add_question(q1)
tut.add_question(q2)
tut.add_question(q3)

tut.preview()
tut.render()
tut.render_docx()
