#### **Question 5**

$\bar{X} \sim N(\mu, {{sigma2}}/n)$ has pdf $g(\bar{x}|\mu)=\frac{1}{\sqrt{ {{sigma2}}/n \sqrt{2\pi}}} e^{-\frac{(\bar{x}-\mu)^2}{2 \times {{sigma2}} / n}}$

Reject $H_0$ if: 
$$
\begin{aligned}
\frac{g(\bar{x} | {{mu0}})}{g(\bar{x} | {{mu1}})} &< k \\
\frac{ \frac{1}{ \sqrt{ {{sigma2}}/n} \sqrt{2\pi} } e^{-\frac{(\bar{x} {{mu0}})^2}{2\times {{sigma2}}/n}} }{\frac{1}{ \sqrt{ {{sigma2}}/n} \sqrt{2\pi} } e^{-\frac{(\bar{x} -{{mu1}})^2}{2\times {{sigma2}}/n}}} &< k {{ticks(1)}}\\
e^{ \frac{(x {{mu0}})^2}{2\times{{sigma2}}/n} - \frac{x +{{mu1}}}{2\times{{sigma2}}/n} } &< k \\
(\bar{x} {{mu0}})^2 + (\bar{x} + {{mu1}})^2 &< \frac{ {{tsigma2 or u}} }{n} ln(k) \\
-{{x_coeff or u}}\bar{x} &< \frac{ {{tsigma2 or u}} }{n} ln(k) \\
\bar{x} &> -\frac{ {{n_num or u}} }{n} ln(k) = c {{ticks(1)}}
\end{aligned}
$$

You can't stop here i.t.o. finding the rejection rule because k(and c) is unknown

$$
\begin{aligned}
\pi(\mu) &= P(\text{Reject }H_0 | \mu) = P_{\mu}(\bar{X} > c) \\
&= P_{\mu}(\frac{\bar{X}-\mu}{2/\sqrt{n}} > \frac{c-\mu}{2/\sqrt{n}}) \\
&= 1 - P_{\mu}( Z \leq \frac{c-\mu}{2/\sqrt{n}}) \\
&= 1 - \Phi(\frac{c-\mu}{2/\sqrt{n}}) {{ticks(1)}}
\end{aligned}
$$

$$
\begin{aligned}
\alpha &= \pi({{mu0}}) = 1 - \Phi(\frac{c + {{mu1}} }{2 / \sqrt{n}})  \\
1 - \alpha &= \Phi(\frac{c + {{mu1}} }{2/\sqrt{n}}) {{ticks(1)}}\\
\Phi^{-1}(1-\alpha) &= \frac{c+ {{mu1}} }{2/\sqrt{n}} = z_{1-\alpha} \\
c &= \frac{2}{\sqrt{n}} z_{1-\alpha}^{-1} 
\end{aligned}
$$

Reject $H_0$ if $\bar{x} > \frac{2}{\sqrt{n}} z_{1-\alpha}^{-1} -1 {{ticks(1)}}$

$$
\begin{aligned}
\beta &= 1 - \pi({{mu1}}) = 1 - \Big[ 1-\Phi \Big(\frac{\frac{2}{\sqrt{n}}z_{1-\alpha}^{-1 -{{mu1}}}}{2/\sqrt{n}} \Big) \Big] \\
&= \Phi(z_{1-\alpha} - \sqrt{n} ) \\
\end{aligned}
$$

a) $n={{n_a}}$ and $\alpha = {{sig_a}}$, 
$$
\begin{aligned}
\beta &= \Phi(z_{1- {{sig_a}} }- \sqrt{ {{n_a}} })  \\
&= \Phi( {{z_a}} - \sqrt{ {{n_a}} } ) \\
&= \Phi( {{bcdf_a}} ) \\
&= {{cdf_a or u}} {{ticks(1)}}
\end{aligned}
$$


b) $n={{n_b}}$ and $\alpha = {{sig_b}}$, 
$$
\begin{aligned}
\beta &= \Phi(z_{1- {{sig_b}} }- \sqrt{ {{n_b}} }) \\
&= \Phi({{z_b}} - \sqrt{ {{n_b}} }) \\
&= \Phi( {{bcdf_b}} ) \\
&= {{cdf_b or u}} {{ticks(1)}}
\end{aligned}
$$


c) $n={{n_c}}$ and $\alpha = {{sig_c}}$, 
$$
\begin{aligned}
\beta &= \Phi(z_{1- {{sig_c}} }- \sqrt{ {{n_c}} }) \\
&= \Phi({{z_c}} - \sqrt{ {{n_c}} }) \\
&= \Phi( {{bcdf_c}} ) \\
&= {{cdf_c or u}} {{ticks(1)}}
\end{aligned}
$$

**Note**
You can either use table C and D or use excel with the following command:
`NORM.S.DIST(NORM.S.INV(1-alpha)-SQRT(n))`


