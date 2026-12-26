# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program reconstructs the table, enumerates all 3003 column sets per abelian group of order sixteen, and checks the parity families. The torus of side four gives 96 sets. For the Golay projection it finds 77 weight-six words spanning 2048 vectors and all 2048 error syndromes.
