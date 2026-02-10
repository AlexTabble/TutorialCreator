#### **Question 2**

a.)Reject $H_0$ if:
$$
\begin{aligned}
\frac{L(\theta_0 | x)}{L(\theta_1 |x)} &< \frac{b}{a} \\
\frac{ {{lr_num or u}} }{ {{lr_denom or u}} } &< \frac{b}{a} \\
x &>{{lr_simp or u}}
\end{aligned}
$$

b.i) First we get $\alpha$ and $\beta$:

$$
\begin{aligned}
\alpha &= P(\text{Reject }H_0 | H_0\text{ true}) = P(x > {{lr_simp or u}} | \theta = {{theta_0}}) \\
&= \int^{\infty}_{ {{lr_simp or u}} } {{lr_num or u}} dx \\
&= {{b1_alpha_eval or u}}\\
&= {{b1_alpha}}
\end{aligned}
$$

$$
\begin{aligned}
\beta &= P(\text{Reject }H_0 | H_1\text{ true}) = P(x \leq {{lr_simp}}| \theta = {{theta_1}}) \\
&= \int_{ {{theta_1 or u}} }^{ {{lr_simp or u}} } {{lr_denom or u}} dx \\
&= {{b1_beta_eval or u}}\\
&= {{b1_beta or u}}
\end{aligned}
$$

Power of the test is $1-\beta = {{b1_power}}$

b.ii)

size of the test is:
$$
\alpha = P(\text{Reject } H_0 | H_0 \text{ true}) = P(x > {{lr_simp or u}}| \theta = {{theta_0}}) = 1
$$

$$
\beta = P(\text{Do not reject }H_0 | H_1\text{ true}) = P(x \leq {{lr_simp or u}}| \theta = {{theta_1}}) = 0
$$

Power of the test is: $1-\beta = 1-0=1$
