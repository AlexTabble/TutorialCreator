#### **Question 4**

$f(x | \lambda) = p(1-p)^x$ so $L(p|x)=p^n(1-p)^{\sum x_i}$

Reject $H_0$ if:
$$
\begin{aligned}
\frac{L({{lambda0}} | x)}{L({{lambda1}} | x)} &< {{beta_coeff}} \\
\frac{ {{lambda0}}^{ {{n}} } {{lambda0_conj or u}}^{\sum x_i} }{ {{lambda1}}^{ {{n}} } {{lambda1_conj or u}}^{\sum x_i} } &< {{beta_coeff}} {{ticks(1)}}\\
{{first_coeff}}({{conj_lambda_base}})^{\sum x_i} &< {{beta_coeff}} \\
\sum x_i &> {{sum_xi_val}} {{ticks(1)}}
\end{aligned}
$$

Size of the test $\alpha$ is:
$$
\begin{aligned}
\alpha &= P(\text{Reject } H_0 | H_0 \text{ true}) = P(\sum x_i > {{sum_xi_val}} | p = {{lambda0}}) {{ticks(1)}}\\
&= 1-P(\sum x_i \leq {{sum_xi_val}} | \sum x \sim N Bin({{n}},{{lambda0}})) \\
&= 1-P(\sum x_i \leq 1 | \sum x \sim N Bin({{n}}, {{lambda0}})) \\
&= 1-F_{\sum x_i}(1) \text{ where } \sum x_i \sim N Bin({{n}},{{lambda0}}) \\
&= 1 - \big[ \binom{ {{n}} + 0 - 1}{0} {{lambda0}}^{ {{n}} } (1- {{lambda0}})^0 + \binom{ {{n}} + 1 - 1 }{1} {{lambda0}}^{ {{n}} }(1-{{lambda0}})^1  \big] \\
&= {{alpha_val}} {{ticks(1)}}
\end{aligned}
$$

$\beta$ is:

$$
\begin{aligned}
\beta &= P(\text{Do not Reject } H_0 | H_1 \text{ true}) = P(\sum x_i \leq {{sum_xi_val}} | p = {{lambda1}}) {{ticks(1)}}\\
&= P(\sum x_i \leq {{sum_xi_val}} | \sum x \sim N Bin({{n}},{{lambda1}})) \\
&= P(\sum x_i \leq 1 | \sum x \sim N Bin({{n}}, {{lambda1}})) \\
&= F_{\sum x_i}(1) \text{ where } \sum x_i \sim N Bin({{n}},{{lambda1}}) \\
&= 1 - \big[ \binom{ {{n}} + 0 - 1}{0} {{lambda1}}^{ {{n}} } (1- {{lambda1}})^0 + \binom{ {{n}} + 1 - 1 }{1} {{lambda1}}^{ {{n}} }(1-{{lambda1}})^1  \big] \\
&= {{beta_val}} {{ticks(1)}}
\end{aligned}
$$

Finally:
$$
{{alpha_coeff}} \alpha + {{beta_coeff}} \beta = {{alpha_coeff}}({{alpha_val}}) + {{beta_coeff}}({{beta_val}})={{final_ans}} {{ticks(1)}}
$$


