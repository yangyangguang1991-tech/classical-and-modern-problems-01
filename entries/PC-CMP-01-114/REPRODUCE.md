# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

The five numerical comparisons use one fixed partial fraction and an infinite periodic tail. The program finds a crossing of trial profiles, checks the differentiated response identities and compares the slope gap with its asymptotic scale.
