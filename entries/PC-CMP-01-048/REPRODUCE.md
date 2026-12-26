# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The program checks all middle-face and rebalanced-face conflicts for radii two through eight after fixing the coordinate sets by symmetry. At radius eight it examines 458752 middle-face candidates and checks 3812608 final conflicts. The all-radius proof is in the article.
