# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

Compare the reference and alternating formulas on four couplings, then the rescaled difference with its limit at the largest period. The 36 amplitude comparisons are numerical.

The main program loads the local files intersections.py. Keep them in this directory. No external phase data are required.
