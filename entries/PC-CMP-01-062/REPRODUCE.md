# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The group bounds for k from 17 through 27 are checked by both recursion and partitions. The divisibility check in dimensions 16 through 26 leaves 23 alone. The three larger examples give respectively 15, 64 and 2048 distinct syndromes.

Also run python quadratic.py for the small dimensions. Integer expansion returns 120 and 53 terms with minimum positive coefficients 1 and 8. The program also compares the rational bounds for 1480 parameter pairs and verifies the two constructions for radii two through eight. The polynomial argument is uniform in the radius.
