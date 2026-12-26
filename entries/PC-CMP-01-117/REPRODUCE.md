# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

At indices 21 and 31 the program compares two descriptions of the same potential at the join for each of 6, 24, 96 and 384 segments. It tests stationarity, local curvature and gain numerically.
