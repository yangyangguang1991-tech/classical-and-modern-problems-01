# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The sixteen numerical tests compare the isolated full transition with the closed phase formula, verify matrix and scalar recursions and repeat the calculation at higher precision. They include a missed rotation at coupling two. These examples use the reference energy.
