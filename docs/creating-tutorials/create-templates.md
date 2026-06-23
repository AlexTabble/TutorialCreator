# Template Creation

Example templates are from the first tutorial created are:

```markdown title="question.md"

#### **Question 1**

Suppose that $(X_1, \dots, X_{ {{n or u}} })$ form a random sample from a **normal distribution** $N(\mu, {{variance or u}})$. The hypotheses are:

$$
H_0: \mu \geq {{hvalue or u}} \quad \text{versus} \quad H_1: \mu < {{hvalue or u}}
$$

Consider the test procedure with critical region:

$$
\bar{X} < {{crit_region or u}}
$$

1. Find the **power function** of this test.  
2. What is the probability of (correctly) rejecting $H_0$ if $\mu = {{mu_b or u}}$?  
3. What is the probability of (incorrectly) rejecting $H_0$ if $\mu = {{mu_c or u}}$?  

```

---

```markdown title="memo.md"

#### **Question 1**

a) The power function is:

$$
\begin{aligned}
\pi(\mu) &= P(\text{Reject } H_0 \mid \mu) \\
&=P(\bar{X} < {{ x_crit }} \mid \bar{X} \sim N(\mu, \frac{ {{ sqrt_variance }} }{ {{ sqrt_n }} })) \\
&=P\Big(Z < \frac{ {{ crit_region }} - \mu }{ \sqrt{ {{ variance }} / {{ n }} }}\Big) \\
&=P(Z < \frac{ {{crit_region}} - \mu }{ {{sqrt_variance}} / {{sqrt_n}} }) \\
&=P(Z < {{x_divdom}}  {{mu_coeff}} \mu | \mu) \\
&= P(Z < {{x_divdom}} {{mu_coeff}} \mu | \mu) \\
&= \Phi({{x_divdom}} {{mu_coeff}} \mu) {{ticks(1)}}
\end{aligned}
$$

b) For $\mu = {{ mu_b }}$:

$$
\begin{aligned}
\pi({{mu_b}}) &= \Phi({{x_divdom}}  {{mu_coeff}}({{mu_b}})) \\
&= \Phi({{mu_b_input}}) \\
&= {{b_ans}} {{ticks(1)}}
\end{aligned}
$$

c) For $\mu = {{ mu_c }}$:

$$
\begin{aligned}
\pi({{mu_c}}) &= \Phi({{x_divdom}} {{mu_coeff}}({{mu_c}})) \\
&= \Phi({{mu_c_input}}) \\
&= {{c_ans}} {{ticks(1)}}
\end{aligned}
$$

**Note**
 $\Phi(\cdot)$ can be obtained from the standard normal table or with `=NORM.S.DIST(..., TRUE)` in Excel. Students must know both ways!

```

Notice that in the first template, the parameters are:
```markdown
{{something or u}}
```

This is how [jinja2](https://jinja.palletsprojects.com/en/stable/) knows where to inject a template

`u` stands for `UNDEFINED`. If a template renders and a parameter is not found,
it won't render otherwise. This is the correct way to insert parameters. **Always
include the `u`**. 

#### Recommended writing

Write the templates with all parameters having `{{something or u}}` and render the 
templates as you're writing the `Loaders` for the questions.

There is a bit of nuance with $\LaTeX$ because of the use of `{ }` brackets everywhere.
If injecting a parameter into a Latex block, jinja2 and latex can confuse the curly
braces.

| **Correct** | **Incorrect** | 
|-------------------------|---------------------------|
| $X_{ {{param or u}} }$ | $X_{{{param or u}}}$ |

Make sure there is a space between the jinja2 and latex curly braces.

