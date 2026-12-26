# Reproducing the result

Use Python 3.11 or later and a C++17 compiler. The full search can take tens of minutes or longer on a single core. Run the commands from this folder. The Python program uses only the standard library. The compiler may omit OpenMP. No network access is needed.

~~~sh
c++ -O3 -std=c++17 -o arithmetic arithmetic.cpp
python verify.py
~~~

With MSVC in its developer shell use the following commands.

~~~powershell
cl /O2 /std:c++17 /EHsc /Fearithmetic.exe arithmetic.cpp
python verify.py
~~~

The native program enumerates the full integer range. The Python program verifies the 150 distinct descent certificates and requires equality with the ordered output of the native search. Its last line confirms the exclusion through 250000. Running python verify.py --descent-only checks only the supplementary mathematics and does not establish coverage. Each witness is a triple of dimension, prime factor and exponent multiplier. The two exceptional dimensions use multiplier one and the separate polynomial tests in the article.

The period-cell enumeration computes the maximum over admissible sizes below 31347 and compares it with the universal bound by squaring positive integers.
