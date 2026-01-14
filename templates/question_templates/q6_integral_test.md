## Testing Integration

Evaluate the following integrals:

{% for item in integrals %}
$$
\int {{ item.expression_latex }} \, d{{ item.variable }}
$$
{% endfor %}
