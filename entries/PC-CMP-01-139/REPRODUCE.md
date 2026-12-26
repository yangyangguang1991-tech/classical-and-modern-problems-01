# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

Test 5880 candidate changes, retaining 456 pairs that meet both adjacent-point tests. The residual cases include vectors with zero new horizontal component.
