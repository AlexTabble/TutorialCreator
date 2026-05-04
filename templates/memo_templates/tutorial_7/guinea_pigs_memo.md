#### **Question 2**

$$
\begin{aligned}
H_0 &: p_1 = \frac{ {{ratio.r}} }{16}, p_2 = \frac{ {{ratio.b}} }{16}, p_3=\frac{ {{ratio.w}} }{16} \\
H_1 &: H_0 \text{ is not true} {{ticks(1)}}
\end{aligned}
$$

we calculate $E_j = n p_{j0}, j=1,2,3$


|  | Red | Black | White |
|--------|----------|---------|-------|
| $O_i$ | {{O.r}} | {{O.b}} | {{O.w}} |
| $E_i$ | {{E.r}} | {{E.b}} | {{E.w}} | 


Reject $H_0$ if $Q_2 > \chi^2_{2, {{chi_sig}} }$

$$
\begin{aligned}
Q_2 &= 2 \sum^k_{j=1} O_j ln(\frac{O_j}{E_j}) {{ticks(1)}}\\
&= {{q2}} \\ \\
\chi^2_{2, {{chi_sig}} } &= {{chi_tab}} {{ticks(1)}}
\end{aligned}
$$

{{decision or u}}

At a {{sig_perc}}% significance level we have {{sentence or u}} evidence to say that the genetic model doesn't hold 

**Note**
The degrees of freedom are $k-1=2$ since the dimension of $\Omega$ is 2, and the dimension of $\Omega_0$ is zero
