# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program encloses the positive root and inverse square by rational bisection. It checks all cyclic window starts at primes 13, 31, 101 and 257. The minimum numbers of qualifying classes are 11, 31, 101 and 257.
