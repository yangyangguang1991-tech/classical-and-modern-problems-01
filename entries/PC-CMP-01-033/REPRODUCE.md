# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The script compares sum and difference tests on the cyclic groups of orders 1 through 25 and seven products. It encloses the constants, verifies the ordering, checks small cyclic lifts and tests both orientations in a finite offset model.
