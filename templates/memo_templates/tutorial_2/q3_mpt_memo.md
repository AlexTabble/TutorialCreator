#### **Question 3**

We must reject $H_0$ if:
$$
\begin{aligned}
\frac{L(\sigma^2_0 | x)}{L(\sigma^2_1 | x)} &< k \\
\frac{(2\pi {{sigma_1}})^{-n/2} exp(\frac{-1}{2({{sigma_1}})}\sum (x_i-0^2))}{(2\pi {{sigma_2}})^{-n/2} exp(\frac{-1}{2({{sigma_2}})} \sum (x_i-0)^2 )} &< k {{ticks(1)}} \\
{{two_power or u}} e^{ {{exp_power or u}} \sum x_i^2} &< k \\
e^{ {{exp_power or u}} \sum x_i^2} &< k {{two_power_over or u}} \\
{{exp_power or u }} \sum x_i^2 &< \ln \Big( k {{two_power_over or u}} \Big) \\
\sum x_i^2 > {{final_expr or u}} = c {{ticks(1)}}
\end{aligned}
$$

then

$$
\begin{aligned}
0.05 = \alpha = P(\text{Reject} H_0 | H_0 \text{ true}) &= P(\sum x_i^2 > c | \sigma^2 = {{sigma_1 or u}}) {{ticks(1)}} \\
&= P(\frac{\sum x_i^2}{\sigma^2} > \frac{c}{\sigma^2} | \sigma^2 = {{sigma_1 or u}}) \\
&= P(T > \frac{c}{ {{sigma_1 or u}} } | T ~ \chi^2_n) \\
&= 1 - P( T \leq T ~ \chi^2_n) {{ticks(1)}}
\end{aligned}
$$

which means

$$
\begin{aligned}
F_T(\frac{c}{ {{sigma_1 or u}} }) &= 0.95 \\
\frac{c}{ {{sigma_1 or u}} } = F_T^{-1}(0.95)
&= {{sigma_1 or u}} F_T^{-1}(0.95)
\end{aligned}
$$

Reject $H_0$ if $\sum x_i^2 > {{sigma_1 or u}} \chi^{-1}(0.95)$

b) Reject $H_0$ if $\sum x_i^2 > 2 \chi^2_{ {{n}} ,0.95}$

thus $\sum x_i^2 > 2( {{chi_val}} ) = {{ two_chi_val }}$

**Note**
Get chi-val either using F-table or by using {{sigma_1}}CHISQ.INV(0.95,9) in Excel

c) $$
\begin{aligned}
\beta = P(\text{Do not reject }H_0 | H_1 \text{ true}) &= P(\sum x_i^2 \leq {{sigma_2}} | \sigma^2 = {{sigma_2}}) \\
&= P(T \leq \frac{ {{two_chi_val}} }{ {{sigma_2}} } | \sigma^2 = {{sigma_2}}) \\
&= F_T({{div_chi}}) \text{ where } T ~ \chi^2_{ {{n}} } \\
&= {{chi_dist}}
\end{aligned}
$$


