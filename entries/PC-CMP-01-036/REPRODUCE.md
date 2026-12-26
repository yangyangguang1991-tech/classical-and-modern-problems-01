# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program certifies six adjacent parameter ranges and two additional comparisons by rational interval arithmetic. It checks the value at density 0.65 and tests the construction in intervals of lengths 109 and 170 by direct selection and coefficient extraction.

For the preliminary comparison run python entropy.py. The program certifies the elementary logarithm comparisons and the three entropy rows using rational bounds. The normalized chord exceeds the midpoint by a number between 0.014749025055 and 0.014749025056.
