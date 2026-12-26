# Reproducing the result

Use Python 3.11 or later with mpmath 1.3.0. Run the commands from this folder with assertions enabled.

~~~sh
python -m pip install mpmath==1.3.0
python verify.py
~~~

For coupling two the program computes the reference phase and test periods for indices 31 and 41. The first centre is approximately 0.07543743257. It compares the direct and reduced equations and checks right-hand gains. These calculations are numerical.
