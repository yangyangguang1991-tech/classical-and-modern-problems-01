# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program includes all three integral basis changes. It checks 9821 products, the two cyclotomic identities, and all residues modulo the square of 59. The multiplicity step removes dimensions 145 and 3626.

Also run python residues.py for the preliminary restrictions. The finite tables cover 23 prime and residue pairs. Only 23 and 59 survive the final row test. The extra calculation at 23 returns minimum support ten. The separation determinants are 16 and −1168.
