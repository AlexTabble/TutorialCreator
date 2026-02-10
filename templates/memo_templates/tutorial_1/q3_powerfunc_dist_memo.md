#### **Question 3**

The power function is:

$$
\pi(\theta) = P(\text{Reject } H_0 \mid \theta) 
= P(X_{(n)} > {{y_crit}} \mid \theta) 
= P(Y > {{y_crit}} \mid \theta) {{ticks(1)}}
$$

where $Y = X_{(n)}$ is the $n$th order statistic. The density of $Y$ is:

$$
\begin{aligned}
f(y) &= n fx(y)(F_x(y))^{n-1} \\
&= n \Big( \frac{y}{\theta} \Big)^{\theta - 1} \Big[\int^y_0  \Big( \frac{x}{\theta} \Big)^{\theta - 1} dx \Big)\Big]^{n-1} \\
&= n \Big( \frac{y}{\theta} \Big)^{\theta - 1} \Big([ (\frac{1}{\theta^{\theta} -1}) \frac{1}{\theta} x^{\theta} ]_0^y \Big)^{n-1} \\
&= n \Big( \frac{y}{\theta} \Big)^{\theta - 1} \Big(\Big( \frac{y}{\theta}  \Big)^{\theta}\Big)^{n-1} \\
&= n \Big( \frac{y}{\theta} \Big)^{\theta - 1} \Big( \frac{y}{\theta} \Big)^{n \theta - \theta} \\
&= n \Big( \frac{y}{\theta} \Big)^{n \theta - 1} {{ticks(1)}} \text{ for } 0 \leq y \leq \theta {{ticks(1)}}
\end{aligned}
$$

Thus the power function:

$$
\begin{aligned}
\pi(\theta) &= 1-P(Y \leq {{y_crit}} | \theta) \\
&= 1-\int^{ {{y_crit}} }_0 n \Big( \frac{y}{\theta} \Big)^{n \theta - \theta} dy \text{ for } 0 \leq y \leq \theta  \\
&= 1-\Big[n \Big(\frac{1}{\theta} \Big)^{n \theta - \theta} \Big( \frac{y^{n \theta}}{n \theta} \Big)\Big]^ { {{y_crit}} }_0 \\
    &= 1-\Big( \frac{ {{y_crit}} }{\theta} \Big)^{n \theta} {{ticks(1)}} \text{ for } \theta \geq {{y_crit}} {{ticks(1)}}
\end{aligned}
$$

If $\theta < {{y_crit}}$ then $\pi(\theta)=P(Y > {{y_crit}} | \theta) = 0 {{ticks(1)}}$
