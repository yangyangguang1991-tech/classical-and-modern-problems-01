# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The finite-torus tests use the three explicit constructions. There are 5, 169 and 25 centres in the respective tori of 25, 2197 and 625 points. At each position the dilation, tripling and fourth-power identities are checked.
