# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The three maximizing block sizes at activity one are 4, 10 and 8 for the full, quenched half-density and annealed half-density cases. Rational intervals distinguish the runner-up in every case. The program also checks the weight-one partition function on all subsets of the interval of length 18.
