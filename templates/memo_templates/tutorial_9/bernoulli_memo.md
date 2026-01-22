## **Question 7**

a) You can use $x$ instead of $\sum x_i$ where $x=\sum x_i$ for:
$$
X_i \sim Bernoulli(p), i=1, \dots, n \text{ and } X= \sum X_i \sim Bernoulli(n,p)
$$

We want a confidence interval for $p(1-p)$. The MLE of p is $\hat{p}=\frac{\sum x_i}{n} {{ticks(1)}}$

So let $h(p)=p(1-p)=p-p^2$, then $h'(p)=1-2p {{ticks(1)}}$

$$
\begin{aligned}
ln(L(\theta | x)) &= \sum x_i ln(p)+ (n-\sum x_i)ln(1-p) \\
&= \frac{n \hat{p}}{p} - \frac{n(1-\hat{p})}{1-p} - \frac{\partial^2}{\partial^2 p^2}
\end{aligned}
$$

$$
\hat{Var}(h(\hat{p}) |p) \approx \frac{\hat{p}(1-\hat{p})(1-2\hat{p})^2}{n} {{ticks(1)}}
$$
and the approximate $1-\alpha$ confidence interval is given by

$$
C(x)_{1-\alpha} = \{ p(1-p): \hat{p}(1-\hat{p})-z_{1-\alpha/2} \sqrt{\frac{\hat{p}(1-\hat{p})(1-2\hat{p})^2}{n}} \leq p(1-p) \leq  \hat{p}(1-\hat{p})+z_{1-\alpha/2} \sqrt{\frac{\hat{p}(1-\hat{p})(1-2\hat{p})^2}{n}}\}
$$

${{ticks(1)}}$

b)
$$
\begin{aligned}
&2z_{1-\alpha/2}\sqrt{\hat{p}(1-\hat{p})(1-2\hat{p})^2}{n} \\
&= 2({{z_score}})\sqrt{ {{p}} {{one_min_p}} ({{one_min_2p}})^2 }{ {{n}} } {{ticks(1)}} \\
&= {{ans}} {{ticks(1)}}
\end{aligned}
$$

