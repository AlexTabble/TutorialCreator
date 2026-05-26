## **Question 1**

We have a sample $X_1,\dots,X_n \sim N(\mu,\sigma^2)$ and want to calculate the sample size $n$ to ensure that the $1-\alpha$ confidence interval for $\mu$ has length at most $\frac{\sigma}{ {{denominator or u}} }$. When $\sigma^2$ is known, the $1-\alpha$ confidence interval for $\mu$ if:

$$
C_{1-\alpha}(X)=\left\{\mu :\bar{X} - z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}}\le \mu \le\bar{X} + z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}}\right\}
$$

where $z_{1-\alpha/2}={{z_score or u}}$ for $\alpha={{alpha or u}}$. Therefore, the length $L$ of the interval is:

$$
\begin{aligned}
L &=2 z_{1-\alpha/2} \frac{\sigma}{\sqrt{n}} \leq \frac{\sigma}{ {{denominator or u}} } {{ticks(1)}} \\
&= \sqrt{n} \geq {{z_coeff or u}} z_{1-\alpha/2} \\
&= n \geq {{z_coeff_sq or u}} z^2_{1-\alpha/2} \\
&= n \geq {{z_coeff_sq or u}} \times {{z_score or u}}^2 \\
&= n \geq {{n_ans or u}} {{ticks(1)}}
\end{aligned}
$$

Because $n$ must be an integer, we have $n \geq {{n_ans_int or u}} {{ticks(1)}}$ to ensure that the $1-\alpha$ confidence interval for $\mu$ has length at most $\frac{\sigma}{ {{denominator or u}} }$.

