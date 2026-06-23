## **Question 2**

a) For a a given $x_1,\dots,x_n$ we chave:
$$
C(X)=\left\{\mu :\bar{X} - t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}\le \mu \le\bar{X} + t_{n-1,\,1-\alpha/2}\,\frac{s}{\sqrt{n}}\right\}
$$
as a $100(1-\alpha)\%$ CI for $\mu$:

For our sample this gives:
$$
\begin{aligned}
C({{data}}) &= \{ \mu: {{mu}} - t_{4,{{alpha}} } \frac{ {{s}} }{ \sqrt{ {{n}} }} \leq \mu \leq {{mu}} + t_{4, {{alpha}} } \frac{ {{s}} }{ \sqrt{ {{n}} }} {{ticks(1)}}\\
&= \{ \mu: {{mu}} - {{tval or u}} \cdot \frac{ {{s}} }{ \sqrt{ {{n}} }} \leq \mu \leq {{mu}} + {{tval or u}} \cdot \frac{ {{s}} }{ \sqrt{ {{n}} }} {{ticks(1)}}\\
&= \mu: {{mu_lb}} \leq \mu \leq {{mu_ub}} {{ticks(1)}}
\end{aligned}
$$

b) An estimate of the {{percentile}}th percentile is 
$$
\begin{aligned}
p_{ {{percentile}} } &= \bar{x} + t_{n-1,1-\alpha} \frac{s}{\sqrt{n}} \\
&= {{mu}} + t_{4, {{alpha_perc}} } \frac{ {{s}} }{ \sqrt{ {{n}} }} \\
&= {{mu}} + {{t_b or u}} \frac{ {{s}} }{ \sqrt{ {{n}} }} \\
&= {{b_ans}} {{ticks(1)}}
\end{aligned}
$$

c) We know that:
$$
P\left[ \frac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}} \leq \sigma^2 \leq \frac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}} \right] = 1-\alpha
$$

or equivalently

$$
\begin{aligned}
C_{1-\alpha}(\sigma)&=\left\{\sigma :\sqrt{\frac{(n-1)S^{2}}{\chi^{2}_{n-1,\,1-\alpha/2}}}\le \sigma \le\sqrt{\frac{(n-1)S^{2}}{\chi^{2}_{n-1,\,\alpha/2}}}\right\}
\end{aligned}
$$

for our sample this implies:

$$
\begin{aligned}
C(x)_{ {{alpha_c}} } &= \{ \sigma^2 :  \frac{ {{ns}} }{\chi^2_{4, {{chi_alpha_lb}}  }}  \leq \sigma^2 \leq  \frac{ {{ns}} }{\chi^2_{4,{{chi_alpha_ub}} }}  \} {{ticks(1)}}
&= \{ \sigma^2 :  \frac{ {{ns}} }{ {{chi_v_lb or u}} }  \leq \sigma^2 \leq  \frac{ {{ns}} }{ {{chi_v_ub or u}} }  \} {{ticks(1)}}
\end{aligned}
$$

In other words,
$$
C(x)_{ {{alpha_c}} } = \{ \sigma^2: {{var_lb}} \leq \sigma^2 \leq {{var_ub}} \} {{ticks(1)}}
$$
and
$$
C(x)_{ {{alpha_c}} }= \sigma : {{std_lb}} \leq \sigma \leq {{std_ub}}
$$

