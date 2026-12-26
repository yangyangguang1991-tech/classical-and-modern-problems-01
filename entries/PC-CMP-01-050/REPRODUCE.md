# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

Enumeration over every abelian group of order four and sixteen returns respectively two and 176 bases across the groups. At order sixteen the split is 8 for the group of exponent four with two factors of order two and 168 for the elementary group. Both representative families are checked through s = 8, including all transpositions through s = 5.
