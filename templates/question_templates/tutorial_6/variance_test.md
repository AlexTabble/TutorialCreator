### **Question 4**

Two drugs for high blood pressure, $A$ and $B$, must be compared.  
{{ n_patients or u}} patients are treated with drug $A$ and the decrease in blood pressure is measured.  
Later, the same {{ n_patients or u}} patients are treated with drug $B$ and blood pressure is measured.  
Assume normality. The paired results are as follows:

#### Decrease in Blood Pressure

| Patient | {% for p in patients %}{{ p if p is not none else '' }}{% if not loop.last %} | {% endif %}{% endfor %} |
|---------|{% for _ in patients %}---|{% endfor %}

| Drug A  | {% for a in drug_a %}{{ a if a is not none else '' }}{% if not loop.last %} | {% endif %}{% endfor %} |
| Drug B  | {% for b in drug_b %}{{ b if b is not none else '' }}{% if not loop.last %} | {% endif %}{% endfor %} |

Copy the table at the top of the next page. Do the following tests.

**a)** Test the null hypothesis that there is no difference in the effects of the two drugs:  
(i) using the Data Analysis tool in Microsoft Excel – simply complete the column in the table.  
(ii) without the computer (hint: see “Rejection Rule Important results to memorize.pdf”).

**b)** The test in (a), except assume that {{ total_patients or u}} patients were randomly assigned to the two drugs, and that the variances are equal.  
(i) using the Data Analysis tool in Microsoft Excel – simply complete the column in the table.  
(ii) without the computer (hint: see “Rejection Rule Important results to memorize.pdf”).

**c)** The test in (b), except assume that the variances are unequal.  
(i) using the Data Analysis tool in Microsoft Excel – simply complete the column in the table.

**d)** The test in (b), except that the variance of the first sample is $\sigma_1^2 = {{ var_1 or u}}$, and the variance of the second sample is $\sigma_2^2 = {{ var_2 or u}}$.  
(i) using the Data Analysis tool in Microsoft Excel – simply complete the column in the table.

For the parts done using Data Analysis in Microsoft Excel, write down and fill in the following table:


|                         | Test (a) (i) | Test (b) (i) | Test (c) (i) | Test (d) (i) |
|-------------------------|--------------|--------------|--------------|--------------|
| Test Statistic          |              |              |              |              |
| Critical Value          |              |              |              |              |
| P-value                 |              |              |              |              |
| Do we reject $H_0$?   |              |              |              |              |
