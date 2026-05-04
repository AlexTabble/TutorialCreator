#### **Question 1**

(a)

$$
\begin{aligned}
H_0&: \text{the probability for an accident is the same for all days of the week}  
\quad \text{or} \quad \\
H_0&: p_i = \frac{1}{7}, \quad i = 1, \dots, 7
\end{aligned}
$$

$$
\begin{aligned}
H_1&: \text{the probability for an accident is not the same for all days of the week} 
\quad \text{or} \quad \\
H_1&: \text{not } H_0 {{ticks(1)}}
\end{aligned}
$$

**Expected counts under  $H_0$:**  
Under $H_0$, all days are equally likely. The expected count for each day is:  

$$
E_i = n p_i = n \cdot \frac{1}{7} = \frac{n}{7}, \quad i = 1, \dots, 7 
$$

(b)

$$
\begin{aligned}
H_0&: \text{an accident is twice as likely on a Saturday than on any other day} 
\quad \text{or} \quad \\
H_0&: p_i = \frac{1}{8}, \ i = 1, \dots, 6; \quad p_7 = \frac{2}{8}
\end{aligned}
$$

$$
\begin{aligned}
H_1&: \text{an accident is not twice as likely on a Saturday than on any other day} 
\quad \text{or} \quad  \\
H_1&: \text{not } H_0 {{ticks(1)}}
\end{aligned}
$$

**Expected counts under  $H_0$:**  

- For days 1–6:  
$$
E_i = n p_i = n \cdot \frac{1}{8} = \frac{n}{8}, \quad i = 1, \dots, 6  
$$

- For Saturday (day 7):  
$$
E_i = n p_i = n \frac{2}{8} = \frac{2n}{8} 
$$

We use the formulas from $(1)\text{ and } (2)$ to get:


| Day | Sunday | Monday | Tuesday | Wednesday | Thursday | Friday | Saturday |
|-------|-------|---------|--------|----------|----------|---------|---------|
| $O_i$      | {% for d in days %}{{ d }}{% if not loop.last %} | {% endif %}{% endfor %} |
| $E_i$(a)   | {% for a in errors_a %}{{ a }}{% if not loop.last %} | {% endif %}{% endfor %} |
| $E_i$(b)   | {% for b in errors_b %}{{ b }}{% if not loop.last %} | {% endif %}{% endfor %} |

(a) Reject $H_0$ if $Q_a > \chi^2_{6, {{sig or u}} } {{ticks(1)}}$

Calculated value:  $Q_a = {{Qa}} < {{chi or u}} = \chi^2_{6, {{sig or u}} } \quad {{ticks(1)}}$

{{decision_a or u}}

At a {{sig_perc}}% significance level we {{can_or_not_1}} reject the model that assumes that the probability for an accident is the same for all days of the week ${{ticks(1)}}$

(b) Reject $H_0$ if$Q_b > \chi^2_{6, {{sig}} } \quad {{ticks(1)}}$

$Q_b = {{Qb}} < {{chi}} = \chi^2_{6, {{sig}} } \quad {{ticks(1)}}$

{{decision_b or u}}
At a {{sig_perc}}% significance level we {{can_or_not_2}} reject the model that assumes that an accident is twice as likely on a Saturday than on any other day ${{ticks(1)}}$
