# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

For each equation the program compares a direct sum over error supports with a binomial count. It checks every combined coefficient and returns positive right sides 1, 2, 1 and 2. The output records the complete columns as well as the weights.
