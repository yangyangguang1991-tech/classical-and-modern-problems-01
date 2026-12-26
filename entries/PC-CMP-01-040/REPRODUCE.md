# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program checks the three torus examples, the prime-size frequency lists, all 625 cone transforms and the permitted characters modulo ten. Reduced row echelon enumeration finds 2, 8 and 12 kernels and 10, 104 and 300 cosets.
