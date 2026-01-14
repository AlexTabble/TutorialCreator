
Solutions:

{% for item in integrals %}
$$
\int {{ item.expression_latex }} \, d{{ item.variable }}
= {{ item.integral_latex }} + C
$$
{% endfor %}
