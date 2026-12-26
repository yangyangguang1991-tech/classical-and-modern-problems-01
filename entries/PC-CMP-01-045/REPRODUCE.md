# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The tests enumerate compatible local edges, the order-seven and order-sixteen quotients, and all sequences with periods through six. The respective five-dimensional counts are 16, 96, 256, 576, 1216 and 2496. A separate search using 192 blocks on the torus of side four recovers the same 96 sets for period four.
