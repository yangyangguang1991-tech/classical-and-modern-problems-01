# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

For three couplings at index 21, the numerical calculation compares the phase, its derivative and the multiplicative distance estimate at 16, 64, 256 and 1024. It requires the final three ratios to be within one percent of one.

The main program loads the local files intersections.py. Keep them in this directory. No external phase data are required.
