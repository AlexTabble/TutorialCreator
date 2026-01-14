### **Memo Question 4**

#### a) Minimizing $a\alpha + b\beta$ 

According to Theorem 1.1, the test that minimizes the **linear combination** 
$a \alpha + b \beta = {{alpha_coeff}} \alpha + {{beta_coeff}} \beta$ **rejects the
null Hypothesis** $H_0: \theta = {{theta_0}}$ if

$$
\frac{ L(\theta_0 | x)}{L (\theta_1 | x)} < \frac{b}{a} = \frac{ {{beta_coeff}} }{ {{alpha_coeff}} }
$$

But

$$
\frac{L({{theta_0}} | x)}{L({{theta_1}} | x)} = \frac{ {{1}} }{ {{lr_denom}} }
$$

Therefore we reject $H_0$ if 

$$
\begin{aligned}
& \frac{1}{ {{lr_denom}} } < \frac{ {{beta_coeff}} }{ {{alpha_coeff}} } {{ticks(2)}}\\
& x > {{lr_result}} {{ticks(1)}}
\end{aligned}
$$

Now we calculate ${{alpha_coeff}} \alpha + {{beta_coeff}} \beta$

#### **Type 1 Error: ** $\alpha$

$$
\begin{aligned}
\alpha &= P(\text{Reject} H_0 | H_0 \text{ true}) \\
&= P(x > \frac{ {{beta_coeff}} }{ {{alpha_coeff}} } | \theta = {{theta_0}}) {{ticks(1)}} \\
&= P(x > {{lr_result}} | \theta = 0) \\
&= \int^1_{ {{lr_result}} } f(x|\theta=0)dx \\
&= 1 - {{lr_result}}
&= {{alpha_val}} {{ticks(1)}}
\end{aligned}
$$

#### **Type 2 Error: ** $\beta$

$$
\begin{aligned}
\beta &= P(\text{Do not reject } H_0 | H_1 \text{ true}) \\
&= P(x \leq {{lr_result}} | \theta = 2) {{ticks(1)}}\\
&= \int^{ {{lr_result}} }_0 ({{lr_denom}}) dx \\
&= \int^{ {{lr_result}} }_0 1 dx \\
&= {{beta_val}} {{ticks(1)}}
\end{aligned}
$$

Therefore ${{alpha_coeff}} \alpha + {{beta_coeff}} \beta = {{alpha_coeff}}({{alpha_val}})+{{beta_coeff}}({{beta_val}}) = {{error_result}} {{ticks(1)}}$

#### b) Neyman–Pearson Most Powerful Test (MPT)

$$
\begin{aligned}
\frac{L(\theta_0 | x)}{L(\theta_1 | x)} &< k {{ticks(2)}}\\
\frac{1}{ {{lr_denom}} } &< k \\
\frac{1}{k} &< {{lr_denom}} \\ 
x > {{simp_lr}} &= c {{ticks(1)}}
\end{aligned}
$$


Now we must find c such that $\alpha = {{alpha_max}}$:

$$
\begin{aligned}
{{alpha_max}} &= P(\text{Reject} H_0 | H_0 true) \\
&= P(x > c | \theta =0) {{ticks(2)}}\\
&= \int^1_c f(x|\theta = 0) dx \\
&- \int^1_c 1 dx \\
&= 1 - c {{ticks(1)}}
&= {{alpha_charlie}} {{ticks(1)}}
\end{aligned}
$$

Finally we calculate $\beta$ for this test (with $c = {{alpha_charlie}}$)

$$
\begin{aligned}
\beta &= P(\text{Do not reject} H_0 | H_1 \text{ true}) \\
&= P(x \leq {{alpha_charlie}} | \theta = {{theta_1}}) {{ticks(1)}}\\
&= \int_0^{ {{alpha_charlie}} } f(x|\theta = {{theta_1}}) dx \\
&= \int_0^{ {{alpha_charlie}} } {{lr_denom}} dx \\
&= {{beta_charlie}} {{ticks(1)}}
\end{aligned}
$$

Thus the power of the test is $1 - \beta$ = {{mpt_result}} ${{ticks(1)}}$
