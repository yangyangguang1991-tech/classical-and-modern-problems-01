# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

For each of three couplings the program tests the signs at two indices numerically and uses rational arithmetic for four pigeonhole estimates on rounded reference constants. These finite tests illustrate the covering argument.

The main program loads the local files intersections.py, coupling.py. Keep them in this directory. No external phase data are required.
