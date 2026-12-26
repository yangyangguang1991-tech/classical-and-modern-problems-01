# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The rational program clips all subdivision constraints for 576 chord and window choices, compares the resulting areas to the two-edge formula and bounds both series coefficients.
