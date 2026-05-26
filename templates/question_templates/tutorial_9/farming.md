## **Question 3**

To test two new lines of hybrid corn under normal farming conditions, a seed company selected eight farms at random and planted both lines in experimental plots on each farm. The yield for the eight locations were:  

Line A : {% for a in yield_data.A %} {{a}}  {% endfor %}

Line B : {% for b in yield_data.B %} {{b}}  {% endfor %}


Assuming joint normality, estimate the difference between the mean yields by a {{ confidence_level or u }}% confidence interval.

