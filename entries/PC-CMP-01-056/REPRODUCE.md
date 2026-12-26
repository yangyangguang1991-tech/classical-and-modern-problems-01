# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The table calculation checks 23 prime and residue pairs. The bounded product enumeration tests 1334115 values and returns 15 candidate lengths, also found by direct trial division through three million. The order-299 separation removes one of those lengths.
