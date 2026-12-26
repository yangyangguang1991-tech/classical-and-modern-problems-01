# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The full run compares direct recurrence and transfer products for ten parameter choices with up to four interfaces each. Agreement is tested for the chosen site and normalized gain. The option --quick runs two smaller comparisons. These are numerical examples.
