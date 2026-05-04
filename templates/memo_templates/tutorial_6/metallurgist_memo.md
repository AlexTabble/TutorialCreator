### Question 1

a) This is a situation of example 2.4 i.e. the on sample test on the mean of a normal distribution (variance unkown) (known as a **t-test**)

$$
\begin{aligned}
H_0 &: \mu = \mu_0 \\
H_1 &: \mu \neq \mu_1  {{ticks(1)}}
\end{aligned}
$$
or 
$$
\begin{aligned}
H_0 &: \mu = {{mu_0}}\\
H_1 &: \mu \neq {{mu_0}}
\end{aligned}
$$

Let $t=\frac{\bar{x}-\mu_0}{s/\sqrt{n}}$. Reject $H_0$ if $|t| \geq t_{n-1, 1-\alpha/2}$.

n = {{n}}, $\mu_0 = {{mu_0}}$, $\bar{x}={{x_mean}}$, $s^2={{variance}}$

$$
|t| = \left| \frac{ {{x_mean}} - {{mu_0}} }{ \sqrt{ {{variance}} } / \sqrt{ {{n}} }}  \right| = {{t_calc}} {{ticks(1)}}
$$

$t_{ {{t_n}}, 1- {{t_alpha}}/2 } = {{t_tab}} {{ticks(1)}}$

{{conclusion}} ${{ticks(1)}}$

At a 10% significance level, we have sufficient evidence to say that the mean $\mu$ 
{{sentence_conclusion}} to the published value of {{pub_val}}

b) This is the situation of exercise 1 of chapter 2
$$
\begin{aligned}
H_0 &: \sigma^2 \leq \sigma^2_0 \\
H_1 &: \sigma^2 > \sigma^2_1
\end{aligned}
$$
or 
$$
\begin{aligned}
H_0 &: \sigma^2 \leq {{sigma_0}}\\
H_1 &: \sigma^2 > {{sigma_0}}
\end{aligned}
$$

Let:
$$
U = \frac{ \sum (x_i - \bar{x})^2}{\sigma_0^2} = \frac{(n-1)s^2}{\sigma_0^2}
$$

Reject $H_0$ if $U > \chi^2_{n-1, 1-\alpha/2}$

n = {{n}}, $\sigma_0^2 = {{sigma_0}}$, $s^2={{variance}}$

$U= \frac{ {{sum_sq}} }{ {{sigma_0}} } = {{U_val}} {{ticks(1)}}$

$\chi^2_{ {{df}}, {{chi_alpha}} }= {{chi_val}} {{ticks(1)}}$

{{conclusion_chi}} ${{ticks(1)}}$

At a 10% significance level, we have sufficient evidence to say that his measurements
{{sentence_conclusion_chi}} have a standard deviation of {{n}} degrees or less ${{ticks(1)}}$


