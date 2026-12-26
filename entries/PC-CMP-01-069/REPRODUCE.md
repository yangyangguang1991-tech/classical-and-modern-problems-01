# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The two size tests cover 192 and 1088 pairs and each retains just the Golay parameters. Direct enumeration of labelled acyclic graphs through five vertices gives 1, 3, 25, 543 and 29281. The program also checks the subset sums in seven notched cubes and the 2048 distinct Golay syndromes.

Run python repetition.py for the corresponding part of the classification. Enumeration over every abelian group of order four and sixteen returns respectively two and 176 bases across the groups. At order sixteen the split is 8 for the group of exponent four with two factors of order two and 168 for the elementary group. Both representative families are checked through s = 8, including all transpositions through s = 5.

Run python coordinates.py for the corresponding part of the classification. For the binary Golay code the permutation stabilizer has size 2520 and its orbit has size 4048. Each of 253 coordinate pairs gives intersection size 1024. The number of affine codes is 5190190950776832000.

Also run python quadratic.py for the small dimensions. Integer expansion returns 120 and 53 terms with minimum positive coefficients 1 and 8. The program also compares the rational bounds for 1480 parameter pairs and verifies the two constructions for radii two through eight. The polynomial argument is uniform in the radius.
