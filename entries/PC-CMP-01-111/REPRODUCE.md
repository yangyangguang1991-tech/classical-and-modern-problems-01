# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The program compares a direct recurrence with a product of fractional linear maps at five single-interface ties for coupling two. The numerical examples use finite differences in the two controls. Full optimality follows from the proof.

For independent fixed-point arithmetic use Node.js 20 or later.

~~~sh
node direct.cjs
node second.cjs
~~~

The first command reproduces the table. The second compares fixed two-interface profiles through index 1601. Control parameters in these programs use floating point. The outputs are numerical, without interval error bounds.
