# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The finite checks exercise the band intervals, rounding rules, forest assignment and group completion. They illustrate the construction. The inequalities for arbitrarily large J are proved in the article.

Run python reserve.py for the initial reserve construction. The program checks numerical inequalities through J equal to 100000 and two finite partition examples. Assertions check every resulting group. The general size bound is proved analytically.
