import numpy as np
from scipy import stats
from pathlib import Path

from tutorialcreator import Loader, Tutorial, TutorialConfig

conf = TutorialConfig(
    config_path=Path("tutorial_code")/"tutorial_6"/"config.yaml",
    header_template_path="tut_header.tex",
)
tut6 = Tutorial(
    name="Tutorial_6", output_dir=Path("generated_tutorials")/"tutorial_6", config=conf
)

np.random.seed(conf.get_tutorial_metadata()["seed"])


class Q1Loader(Loader):

    def compute(self, p):

        # values = [1281, 1274, 1276, 1268, 1276] # used for testing
        # pub_val = 1270

        values = np.array([1281,1274,1276,1268,1276]) + np.round(np.random.uniform(-5,2, size=5))
        values = values.tolist()
        
        pub_val = np.random.choice(np.arange(1250,1292,10))
        
        df = len(values)
        x_mean = np.mean(values)
        variance = np.var(values, ddof=1)
        n = len(values)
        t_calc = np.abs((x_mean - pub_val) / (np.sqrt(variance) / np.sqrt(n)))
        t_n = n - 1
        t_alpha = np.random.choice([0.1,0.05,0.01])

        t_tab = stats.t.ppf(0.95, t_n)

        sigma_0 = df**2
        sum_sq = np.sum((values - x_mean) ** 2)
        mu_0 = pub_val
        u_val = sum_sq / sigma_0
        chi_val = stats.chi2.ppf(0.95, df=t_n)

        conc_1 = "Reject $H_0$" if t_tab < t_calc else "Do not reject $H_0$"
        sconc_1 = "is not" if t_tab < t_calc else "is "
        conc_2 = "Reject $H_0$" if u_val > chi_val else "Do not reject $H_0$"
        sconc_2 = "do " if u_val > chi_val else "do not "

        return {
            "values": values,
            "pub_val": pub_val,
            "df": df,
            "n": n,
            "x_mean": round(x_mean, 4),
            "variance": round(variance, 4),
            "t_calc": round(t_calc, 4),
            "t_n": t_n,
            "t_alpha": t_alpha,
            "t_tab": round(t_tab, 4),
            "sigma_0": round(sigma_0, 4),
            "sum_sq": round(sum_sq, 4),
            "mu_0": mu_0,
            "U_val": round(u_val, 4),
            "chi_alpha": 0.95,
            "chi_val": round(chi_val, 4),
            "conclusion": conc_1,
            "sentence_conclusion": sconc_1,
            "conclusion_chi": conc_2,
            "sentence_conclusion_chi": sconc_2,
        }


class Q2Loader(Loader):

    def compute(self, p):

        n = 9 # used for testing
        # t0 = 3
        # tval_b = 2.9

        
        values = np.array([3.7, 4.5, 3.9, 5.2, 5.8, 3.1, 3.3, 3.5, 4.4])
        values = values + np.round(np.random.uniform(low=0,high=0.9,size=9),1)
        values = values.tolist()
        t0 = np.random.randint(2, 5)
        tval_b = 2.9 - np.round(np.random.uniform(0.1, 0.4), 1)
        
        y_min = np.min(values)
        two_n = 2 * n
        y1_tab = t0 / (0.01 ** (1 / two_n))

        conc1 = "Reject $H_0$" if y_min >= y1_tab else "Do not reject $H_0$"
        sconc1 = "is not greater than" if y_min >= y1_tab else "is greater than"

        b_ans = 0.01 * (tval_b / t0) ** two_n

        return {
            "n": n,
            "values": values,
            "t0": t0,
            "tval_b": tval_b,
            "two_n": two_n,
            "y_1": y_min,
            "y1_tab": round(y1_tab, 4),
            "conclusion": conc1,
            "sentence_conclusion": sconc1,
            "b_ans": round(b_ans, 4),
        }


class Q3Loader(Loader):

    def compute(self, p):

        X_values = [12.5, 15.3, 12.4, 13.2, 12.6, 14.9]
        Y_values = [13.4, 13.8, 15.3, 13.6, 12.8, 13.3, 12.4]

        X_values = np.array(X_values) + np.round(np.random.uniform(low=-0.9,high=0.9,size=6))
        Y_values = np.array(Y_values) + np.round(np.random.uniform(low=-0.9,high=0.9,size=7))
        
        nx = len(X_values)
        ny = len(Y_values)

        sum_x = np.sum(X_values)
        sum_y = np.sum(Y_values)

        t = sum_x / (sum_x + sum_y)

        alpha = np.random.choice([0.1,0.05])

        bval_lower = stats.beta.ppf(alpha, nx, ny)
        bval_upper = stats.beta.ppf(1 - alpha, nx, ny)

        return {
            'alpha' : alpha,
            "X_values": X_values,
            "Y_values": Y_values,
            "nx": nx,
            "ny": ny,
            "sum_x": round(sum_x, 1),
            "sum_y": round(sum_y, 1),
            "t": round(t, 4),
            "bval_lower": round(bval_lower, 4),
            "bval_upper": round(bval_upper, 4),
        }


class Q4Loader(Loader):

    def compute(self, p=None):
        patients = list(range(1, 13))  # [1, 2, ..., 12]
        drug_a = np.array([9, 6, 1, 3, 5, 3, 8, 7, 9, 5, -2, 3])
        drug_b = np.array([1, 1, -3, 5, 3, 5, 5, 1, 4, 0, 5, -3])

        drug_a = drug_a + np.random.randint(low=-2,high=2,size=12)
        drug_b = drug_b + np.random.randint(low=-2,high=2,size=12)
        

        n = len(patients)

        n = np.random.randint(8, 13)

        d = drug_a - drug_b
        d_mean = np.sum(d) / n
        d_var = np.var(d, ddof=1)

        t_calc = (d_mean) / (np.sqrt(d_var / n))
        t_tab, p_rel = stats.ttest_rel(drug_a, drug_b)
        conc1 = "Reject $H_0$" if t_calc > t_tab else "Do not reject $H_0$"
        sconc1 = "Sufficient evidence" if t_calc > t_tab else "Insufficient evidence"

        s_p = ((n - 1) * np.var(drug_a, ddof=1) + (n - 1) * np.var(drug_b, ddof=1)) / (
            2 * n - 2
        )

        x_mean = np.mean(drug_a)
        y_mean = np.mean(drug_b)

        t_calc2 = np.abs(x_mean - y_mean) / np.sqrt((2 / n) * round(s_p, 5))

        t_tab_2, p_ind = stats.ttest_ind(
            drug_a, drug_b, equal_var=True
        )

        conc2 = "Reject $H_0$" if t_calc2 > t_tab_2 else "Do not reject $H_0$"
        sconc2 = "Sufficient evidence" if t_calc2 > t_tab_2 else "Insufficient evidence"

        test3= stats.ttest_ind(drug_a,drug_b,equal_var=False)
        t_tab3 = stats.t.ppf(1-0.05/2,test3.df)


        z_calc4 = d / np.sqrt(20/n + 4/n)

        p_val4 = 2 * (1 - stats.norm.cdf(abs(z_calc4)))
        z_crit4 = stats.norm.ppf(1 - 0.05/2)

        table = {
            'a' : [round(t_calc,4),round(t_tab,4),round(p_rel,4), 'No' if p_rel < 0.05 else 'Yes'],
            'b' : [round(t_calc2,4), round(t_tab_2,4), round(p_ind,4), 'No' if p_ind < 0.05 else 'Yes'],
            'c' : [round(test3.statistic,4), round(t_tab3,4), round(test3.pvalue,4), "No" if test3.pvalue< 0.05 else 'Yes'],
            'd' : [round(z_calc4[0],4), round(z_crit4,4), round(p_val4[0],4), 'No' if p_val4[0] < 0.05 else '']
        }

        return {
            't' : table,
            "patients": patients,
            "drug_a": drug_a,
            "drug_b": drug_b,
            "n_patients": 12,
            "total_patients": 24,
            "var_1": 20,
            "var_2": 4,
            "diff_mean": round(d_mean, 2),
            "diff_std": round(np.sqrt(d_var), 2),
            "n_t": n - 1,
            "t_alpha": 0.95,
            "t_calc": t_calc,
            "t_tab": t_tab,
            "conclusion_1": conc1,
            "sentence_conc1": sconc1,
            "s_p": s_p,
            "x_mean": x_mean,
            "y_mean": y_mean,
            "n2": 2 * (n - 1),
            "t_tab2": t_tab_2,
            "t_calc2": t_calc2,
            "conclusion2": conc2,
            "sconc2": sconc2,
            "n": n,
        }


q4 = Q4Loader()
q4.compute(None)

TUT_ROOT = Path('tutorial_6')
questions = [
    (
        "Q1",
        TUT_ROOT / "metallurgist.md",
        TUT_ROOT / "metallurgist_memo.md",
        Q1Loader(),
    ),
    (
        "Q2",
        TUT_ROOT / "normal_AB_test.md",
        TUT_ROOT / "normal_AB_test_memo.md",
        Q2Loader(),
    ),
    (
        "Q3",
        TUT_ROOT / "theta_test.md",
        TUT_ROOT / "theta_test_memo.md",
        Q3Loader(),
    ),
    (
        "Q4",
        TUT_ROOT / "variance_test.md",
        TUT_ROOT / "variance_test_memo.md",
        Q4Loader(),
    ),
]

tut6.add_questions(questions)

tut6.preview()
tut6.render()
tut6.render_docx()
