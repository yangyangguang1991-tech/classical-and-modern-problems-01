# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

Check the row weights for all orders up to 32 and normalized bounds for the central row at three heights and orders 1, 2 and 5. The additional window frequencies use rounded reference phases.

The main program loads the local files intersections.py, coupling.py, blocks.py. Keep them in this directory. No external phase data are required.
