# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The three matrices are included in the program. Exact angle enclosures and Gram determinants give successive exponents 634, 84 and 63. Among 9821 products there are eighteen square tests that succeed before applying the additional restrictions.

Also run python residues.py for the preliminary restrictions. The finite tables cover 23 prime and residue pairs. Only 23 and 59 survive the final row test. The extra calculation at 23 returns minimum support ten. The separation determinants are 16 and −1168.
