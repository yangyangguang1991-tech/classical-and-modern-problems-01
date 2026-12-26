# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The general-radius program checks 197 thresholds and removes 129 odd volumes and 786 further pairs by integer division. The remaining case has radius four and length 25 and is excluded using the two displayed residue histograms. The logarithmic formula is compared with 35828 direct computations.

Run python deficit.py for the preliminary estimate. The two maximizations of reciprocal charges agree for caps one through eighteen. The maximum normalized bound for radii four through nineteen is 61556/17745. The program enumerates all tournaments through six vertices and checks eight finite examples of the counting identities.

Run python pairs.py for the corresponding radius. The tests enumerate compatible local edges, the order-seven and order-sixteen quotients, and all sequences with periods through six. The respective five-dimensional counts are 16, 96, 256, 576, 1216 and 2496. A separate search using 192 blocks on the torus of side four recovers the same 96 sets for period four.

Run python triples.py for the corresponding radius. The group bounds for k from 17 through 27 are checked by both recursion and partitions. The divisibility check in dimensions 16 through 26 leaves 23 alone. The three larger examples give respectively 15, 64 and 2048 distinct syndromes.

Also run python quadratic.py for the small dimensions. Integer expansion returns 120 and 53 terms with minimum positive coefficients 1 and 8. The program also compares the rational bounds for 1480 parameter pairs and verifies the two constructions for radii two through eight. The polynomial argument is uniform in the radius.
