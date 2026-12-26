# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program checks the coefficient zeros and all 529 splitting tests, generates the 299 vectors by subsets of coordinates, and computes the two determinants by rational elimination. Expected determinants are 16 and −1168.
