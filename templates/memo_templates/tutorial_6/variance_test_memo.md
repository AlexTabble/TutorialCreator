#### **Question 4**

a) (ii)
This is the situation of ch2 exercise 9 i.e. the two sample (dependent samples) tests on the means of normal distribution (variances equal but known)

$$
\begin{aligned}
H_0 &: \mu_1 = \mu_2 \\
H_1 &: \mu_1 \neq \mu_2 {{ticks(1)}}
\end{aligned}
$$

Let $t=\frac{\bar{d}-0}{s_d / \sqrt{n}}$. Reject $H_0$ if $|t| > t_{n-1, 1-\alpha/2} {{ticks(1)}}$

$$
|t| = \frac{ {{diff_mean}} - 0}{ {{diff_std}} / \sqrt{ {{n}} }} = {{t_calc}} {{ticks(1)}}
$$

$t_{ {{n_t}}, {{t_alpha}} }={{t_tab}}$

{{conclusion_1}}

At a 5% significance level, there is {{sentence_conc1}} to say that the mean for drug A is not equal to the mean of drug B

b) (ii)

This is the situation of example 2.6 i.e. the two sample (independent samples) test on the mean of normal distributions (variances equal but unkown)

$$
\begin{aligned}
H_0 &: \mu_1 = \mu_2 \\
H_1 &: \mu_1 \neq \mu_2 {{ticks(1)}}
\end{aligned}
$$

$$
t = \frac{ \bar{x} - \bar{y}}{\sqrt{\frac{1}{n}+\frac{1}{m}} s_p}
$$
Reject $H_0$ if $|t| > t_{n+m-2, 1-\alpha/2} {{ticks(1)}}$ 

$$
\begin{aligned}
s_p^2 &= \frac{(n-1)s_n^2 + (m-1)s_m^2}{n+m-2} \\
&= {{ s_p }}
\end{aligned}
$$

$$
\begin{aligned}
|t| &= \frac{|{{x_mean}} - {{y_mean}}|}{\sqrt{(\frac{1}{ {{n}} }+\frac{1}{ {{n}} }) {{s_p}}}} \\
&= {{t_calc2}}
\end{aligned}
$$

$t_{ {{n2}}, 0.975 } = {{t_tab2}}$

{{conclusion2}}

At a 5% significane level there is {{sconc2}} to say that the mean for drug A is nog equal to the mean of drug B

((ii))

| Statistic              | Test (a)(i) | Test (b)(i) | Test (c)(i) | Test (d)(i) |
|------------------------|-------------|-------------|-------------|-------------|
| Test statistic         | {{ t.a[0] }} | {{ t.b[0] }} | {{ t.c[0] }} | {{ t.d[0] }} |
| Critical value         | {{ t.a[1] }} | {{ t.b[1] }} | {{ t.c[1] }} | {{ t.d[1] }} |
| P-value                | {{ t.a[2] }} | {{ t.b[2] }} | {{ t.c[2] }} | {{ t.d[2] }} |
| Reject $H_0$?          | {{ t.a[3] }} | {{ t.b[3] }} | {{ t.c[3] }} | {{ t.d[3] }} |
