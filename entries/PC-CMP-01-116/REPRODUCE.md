# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

At coupling three halves the program evaluates reference indices 21 and 31 and finite test words on the two sides. It compares the cell multiplier, height changes and scaled indices. The calculations use the infinite periodic remainder.
