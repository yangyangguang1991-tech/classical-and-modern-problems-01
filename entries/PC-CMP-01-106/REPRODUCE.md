# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The program tests six finite grids with five choices at each of six sites, sums the predicted winner analytically and runs ten periodic-tail examples at two precisions. For coupling two compare the observed values with the table. These numerical tests illustrate the proof.
