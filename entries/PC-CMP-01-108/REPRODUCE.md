# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The floating-point examples at fixed phase one scan eight sites for each of three amplitudes at two precisions. The strongest tested sites are 102, 202 and 402. The integer example uses a separate rational amplitude.

Run node discs.cjs with Node.js 20 or later for the rigorous gain at amplitude 1/43. Divide the positive endpoints by the output unit.
