# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program constructs 96 strict row witnesses and compares rational midpoint sums at heights 32, 128 and 512 to the scaled leading term.
