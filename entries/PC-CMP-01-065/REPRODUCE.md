# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The 3072 terms give 117 displacement orbits outside the original forbidden set, with 67 positive coefficients and no negative coefficient. The direct and binomial calculations agree. The seven possible compensations at each of seven indices give 823543 tuples and exactly eight survive.
