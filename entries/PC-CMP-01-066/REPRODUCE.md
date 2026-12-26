# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

Direct exact cover and the formulas agree on 24 rectangular examples. In dimension three the counts for periods 4 by 4 by 4, 4 by 4 by 6, and 4 by 6 by 6 are 744, 4872 and 34184. The six residue tables at length four check the positive examples. Exhaustion there uses the stated theorem of Schmerl.

Run python seven.py for the corresponding part of the classification. The 3072 terms give 117 displacement orbits outside the original forbidden set, with 67 positive coefficients and no negative coefficient. The direct and binomial calculations agree. The seven possible compensations at each of seven indices give 823543 tuples and exactly eight survive.

Run python dimensions.py for the corresponding part of the classification. The group bounds for k from 17 through 27 are checked by both recursion and partitions. The divisibility check in dimensions 16 through 26 leaves 23 alone. The three larger examples give respectively 15, 64 and 2048 distinct syndromes.

Run python golay.py for the corresponding part of the classification. The program checks 5759 partitions, 253 pairs of axes and all 20 ordinary and complemented period conditions with step from 1 through 10. Each sequence row lists step, complement bit, nonaffine sequences and translation classes. The two-generator tests cover 256 cases. Uniform period two gives 5190190950776832000 sets.

Run python coordinates.py for the corresponding part of the classification. For the binary Golay code the permutation stabilizer has size 2520 and its orbit has size 4048. Each of 253 coordinate pairs gives intersection size 1024. The number of affine codes is 5190190950776832000.

Also run python quadratic.py for the small dimensions. Integer expansion returns 120 and 53 terms with minimum positive coefficients 1 and 8. The program also compares the rational bounds for 1480 parameter pairs and verifies the two constructions for radii two through eight. The polynomial argument is uniform in the radius.
