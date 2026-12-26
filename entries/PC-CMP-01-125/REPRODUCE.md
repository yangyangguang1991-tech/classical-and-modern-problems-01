# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

Compare the direct polygon calculation and hinge formula in 14256 cases including 868 positive areas. The numerical quadrature then compares the three onset laws down to a displacement of 1e-24.
