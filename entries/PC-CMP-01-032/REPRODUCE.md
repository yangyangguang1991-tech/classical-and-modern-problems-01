# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The main calculation encloses the two optimizers, the Poisson slope and the fixed-size coefficient by rational arithmetic. It also counts Sidon sets in intervals of 18, 40, 60 and 42 positions using translation and forbidden differences. Run python verify.py --direct to compare every count with a slower recursion that uses no translation reduction or forbidden-position masks. The Poisson optimizer is between 5.50712292913458 and 5.50712292913459.
