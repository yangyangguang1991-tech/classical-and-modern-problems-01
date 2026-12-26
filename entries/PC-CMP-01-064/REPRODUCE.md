# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program checks 5759 partitions, 253 pairs of axes and all 20 ordinary and complemented period conditions with step from 1 through 10. Each sequence row lists step, complement bit, nonaffine sequences and translation classes. The two-generator tests cover 256 cases. Uniform period two gives 5190190950776832000 sets.

Also run python groups.py for the preliminary bounds. At eight labels the local examples give 168 labelled arrows and 5418 compatible pairs. For k from 17 through 27 the dynamic recursion and the enumeration of partitions must agree at every size. The first and last ratios are 47/8 and 332/13.

Run python coordinates.py for the permutation calculation. For the binary Golay code the permutation stabilizer has size 2520 and its orbit has size 4048. Each of 253 coordinate pairs gives intersection size 1024. The number of affine codes is 5190190950776832000.
