#### **Question 3**

The hypotheses in an $r \times c$ contingency tables: 

$$
\begin{aligned}
H_0 &: p_{ij} = p_i p_j, i=1,\dots,r \text{ and } j=1,\dots,c  \\
H_1 &: \text{not } H_0 {{ticks(1)}}
\end{aligned} 
$$

or

$$
\begin{aligned}
H_0 &: \text{Intelligence and economic level are independent} \\
H_1 &: \text{Intelligence and economic level are dependent}
\end{aligned}
$$


{{counts_table or u}}


Under the null hypotheses, the expected counts are given by:
$$
E_{i} = \frac{N_i N_j}{n}
$$

{{expected or u}}

Then we use $O_{ij} ln(\frac{O_{i}}{E_{ij}})$ to get:

{{chi_table or u}}

Reject $H_0$ if $Q_4 > \chi^2_{4, {{alpha_cong or u}} } {{ticks(1)}}$

$$
\begin{aligned}
Q4 &= 2 \sum^r_{i=1} \sum^c_{j=1} O_{i} ln(\frac{O_{ij}}{E_{ij}}) \\
&= 2 \times {{table_sum or u}} {{ticks(1)}}\\ 
&= {{calc_val or u}}
\end{aligned}
$$

$\chi^2_{4, {{alpha_cong}} }= {{chi_crit}} {{ticks(1)}}$

The degrees of freedom are $(r-1)(c-1)=(3-1)(3-1)=4$

{{decision or u}} ${{ticks(1)}}$

At a {{sig or u}}% level, we have {{suff or u}} evidence to say that there is a relationship
between Intelligence and economic level ${{ticks(1)}}$
