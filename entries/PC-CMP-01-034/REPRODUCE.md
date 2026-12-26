# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

After checking the upper-bound constants and small groups, the program tests all subsets of sign orbits in every odd cyclic order from 3 to 21. It compares the signed-sum criterion with all choices of signs. It also tests the example modulo 11.
