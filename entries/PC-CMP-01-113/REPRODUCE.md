# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

Eighteen trial pairs use three indices, three depths and two offsets. The program compares tail sums and their energy derivatives with root differentiation. It tests a positive average improvement by duplication in these numerical cases.
