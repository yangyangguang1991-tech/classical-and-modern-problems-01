# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The program starts from eleven integral cards in ascending degree order. It reports the Hadamard bound 101, the successive lengths 50, 17, 14, 9, 6, 2 and 1, and the unique constant 2.

For the preliminary result run `node determinants.cjs`. The exhaustive five-vertex test has 1024 inputs. The count with determinant two modulo four is 252. Exactly 448 have at most two even principal cofactors. The larger orders are fixed-seed samples.
