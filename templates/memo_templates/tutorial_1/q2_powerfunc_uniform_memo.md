#### **Question 2**

Let $Y_n = \max(X_1, \dots, X_n)$. The density of $Y_n$ is:

$$
\begin{aligned}
f_{Y_n}(y) &= n f_X(y) [F_X(y)]^{n-1} \\
&= n \frac{1}{\theta}(\int^{y_n}_{0} \frac{1}{\theta} dx)^{n-1} \\
&= n \frac{1}{\theta}(\frac{1}{\theta})^{n-1}(\left[x \right]^{y_n}_0)^{n-1} \\
&= \frac{ny_n^{n-1}}{\theta^n} {{ticks(1)}} \text{ for } 0 \leq y_n \leq \theta
\end{aligned}
$$

$Y_n = X_{(n)}$, i.e. the $n^{th}$ order statistic. We need the density of $Y_n$:

for $0 \leq y_n \leq \theta {{ticks(1)}}$

$X_i \sim Uniform(0, \theta)$
Thus the power function is:

$$
\begin{aligned}
\pi(\theta) &= P(Y_n < {{yn_crit_reg}} | \theta) \\  
&= \int^{ {{yn_crit_reg}} }_0  \frac{n y^{n-1}_n}{\theta^n} dy_n \\
&= \frac{n}{\theta^n} [\frac{y^n_n}{n}]^{ {{yn_crit_reg}} }_0 \\
&= (\frac{ {{yn_crit_reg}} }{\theta})^n \text{ for } \theta \geq {{yn_crit_reg}} {{ticks(1)}}
\end{aligned}
$$

Finally:

If $\theta < {{yn_crit_reg}} \text{ then } \pi(\theta) = P(Y_n < {{yn_crit_reg}} | \theta) =1 {{ticks(1)}}$  

