# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program encloses the positive root, its extremal coefficient and two reciprocals. It also enumerates all 262144 subsets of the interval of length 18, compares two Sidon tests and verifies the lifted lower construction. There are 3694 Sidon subsets including the empty set.
