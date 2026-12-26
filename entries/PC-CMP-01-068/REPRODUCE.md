# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The reduced table of 192 pairs and the independent larger table of 1088 pairs both retain only radius three in dimension 23. The binary syndrome image has size 2048. The generating-function comparison checks 2231 sign lists.

Also run python quadratic.py for the small dimensions. Integer expansion returns 120 and 53 terms with minimum positive coefficients 1 and 8. The program also compares the rational bounds for 1480 parameter pairs and verifies the two constructions for radii two through eight. The polynomial argument is uniform in the radius.
