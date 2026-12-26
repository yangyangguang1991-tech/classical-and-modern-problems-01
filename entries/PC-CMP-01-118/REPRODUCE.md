# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The numerical solver tests coefficients at indices 21 and 31, then tunes a crossing of the two reference conditions and compares four trial words at initial index 4 and repeating index 16. No finite test assigns an eventual merger pattern to a specific coupling.
