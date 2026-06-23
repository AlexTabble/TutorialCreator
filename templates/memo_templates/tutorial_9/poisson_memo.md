## **Question 6**

a) Now $n=4$ and $y_0=\sum x_i = {{y0}}$. According to (3.20), a {{confidence_level}} confidence interval for $\lambda$ is:

$$
\begin{aligned}
C(y_0)_{ {{sig}} } &= \{ \lambda: \frac{1}{2n} \chi^2_{2y_0, \alpha/2} \leq \lambda \leq \frac{1}{2n} \chi^2_{2(y_0+1),1-\alpha/2}\} \\
&= \{ \lambda : \frac{1}{8} \chi^2_{ {{two_y0}}, {{crit_lb}} } \leq \lambda \leq \frac{1}{8} \chi^2_{ {{two_y0p1}}, {{crit_ub}} }\} {{ticks(1)}}\\ 
&= \{ \lambda : {{lb}} \leq \lambda \leq {{ub}} \} {{ticks(1)}}
\end{aligned}
$$

b) Using the Poisson tables, we want to find $\lambda_1$  so that  

$P[Y \le {{ y0 }} \mid n\lambda_1] = {{ alpha_over_2  or u}}$

From the available table we see that the closest we can get to the required probability is when  $n\lambda_1 = {{ n_lambda_lower or u}}$ , i.e.  

$P[Y \le {{ y0 }} \mid n\lambda_1 = {{ n_lambda_upper or u}}] = {{ p_lower or u}}$

Similarly, we want $\lambda_2$ so that  

$P[Y \ge {{ y0 }} \mid n\lambda_2] = {{ alpha_over_2 or u}}$

i.e.

$P[Y \le {{ y0 - 1 }} \mid n\lambda_2] = {{ one_minus_alpha_over_2 or u}}$

and from the tables follows  

$P[Y \le {{ y0 - 1 }} \mid n\lambda_2 = {{ n_lambda_lower or u}}] = {{ p_upper or u}}$

So our confidence interval is not {{ confidence_level }}, but {{ achieved_conf }}, and  

$$
\begin{aligned}
C(y_0)_{{ confidence_level}} &= \{\lambda : {{ n_lambda_lower or u}} \le n\lambda \le {{ n_lambda_upper or u}} \} \\
&= \{ \lambda : {{ n_lambda_lower or u}} \le 4 \lambda \le {{ n_lambda_upper or u}} \} \\
&= \{ \lambda : {{ lambda_lower or u}} \le \lambda \le {{ lambda_upper or u}} \}
\end{aligned}
$$

