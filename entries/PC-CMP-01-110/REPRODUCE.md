# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The integer program uses the six specified decimal centres embedded in the source and verifies strict contraction, the physical root and both Hessian signs. The first interior index is 1199 and the period 800. The displayed decimal bounds summarize comparisons made by integer arithmetic.

Run python coverage.py for the rational phase measures through 512 steps. For the two numerical families install mpmath 1.3.0 and run

~~~sh
python -m pip install mpmath==1.3.0
python period.py
python period.py --two-switch
~~~

Compare the rows for index 3001 with the two examples. The first family includes two infeasible stationary points, flagged by a false value of the inside field.
