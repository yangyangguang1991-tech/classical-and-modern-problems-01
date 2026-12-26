# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The phase coefficients are estimated at two precisions. For the rounded coefficients the integer search covers dyadic blocks from 128 through the block ending at 2 to the power 70 minus one. It checks direct enumeration below 131072, residue counts and six reference encounters.

The main program loads the local files intersections.py, coupling.py. Keep them in this directory. No external phase data are required.
