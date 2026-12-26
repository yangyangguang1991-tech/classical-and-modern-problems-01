# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program verifies the quadratic loss for every bad count at both large group sizes in radii four through nine. The ten rational margins are printed for four sample parameters. A positive minimum means the criterion applies.

Run python deficit.py for the preliminary estimate. The two maximizations of reciprocal charges agree for caps one through eighteen. The maximum normalized bound for radii four through nineteen is 61556/17745. The program enumerates all tournaments through six vertices and checks eight finite examples of the counting identities.
