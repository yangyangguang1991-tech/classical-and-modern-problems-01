# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The output lists slopes, chosen columns, holes and all resulting groups for four examples. They have 24, 38, 50 and 60 groups, respectively. Assertions check exact coverage and all unordered sums. The finite examples illustrate the flow and do not specify an effective threshold in the asymptotic theorem.
