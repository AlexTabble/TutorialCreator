#### **Question 1**

a) The power function is:

$$
\begin{aligned}
\pi(\mu) &= P(\text{Reject } H_0 \mid \mu) \\
&=P(\bar{X} < {{ x_crit }} \mid \bar{X} \sim N(\mu, \frac{ {{ sqrt_variance }} }{ {{ sqrt_n }} })) \\
&=P\Big(Z < \frac{ {{ crit_region }} - \mu }{ \sqrt{ {{ variance }} / {{ n }} }}\Big) \\
&=P(Z < \frac{ {{crit_region}} - \mu }{ {{sqrt_variance}} / {{sqrt_n}} }) \\
&=P(Z < {{x_divdom}}  {{mu_coeff}} \mu | \mu) \\
&= P(Z < {{x_divdom}} {{mu_coeff}} \mu | \mu) \\
&= \Phi({{x_divdom}} {{mu_coeff}} \mu) {{ticks(1)}}
\end{aligned}
$$

b) For $\mu = {{ mu_b }}$:

$$
\begin{aligned}
\pi({{mu_b}}) &= \Phi({{x_divdom}}  {{mu_coeff}}({{mu_b}})) \\
&= \Phi({{mu_b_input}}) \\
&= {{b_ans}} {{ticks(1)}}
\end{aligned}
$$

c) For $\mu = {{ mu_c }}$:

$$
\begin{aligned}
\pi({{mu_c}}) &= \Phi({{x_divdom}} {{mu_coeff}}({{mu_c}})) \\
&= \Phi({{mu_c_input}}) \\
&= {{c_ans}} {{ticks(1)}}
\end{aligned}
$$

**Note**
 $\Phi(\cdot)$ can be obtained from the standard normal table or with `=NORM.S.DIST(..., TRUE)` in Excel. Students must know both ways!
 
