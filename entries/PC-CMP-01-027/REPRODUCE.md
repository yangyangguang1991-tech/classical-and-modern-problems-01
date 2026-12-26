# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The comparison checks every length from 1 through 15 with each of 1 through 4 colours. It requires agreement on 60 decisions and checks the sums and coverage of every positive witness. To decide a single case use python verify.py 12 3. The first argument is length, the second is the maximum number of colours. Runtime can grow rapidly.
