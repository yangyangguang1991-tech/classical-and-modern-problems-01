# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

Use a 64-bit runtime with at least 2 GiB of available memory and allow several minutes. The exchange produces matching ordinary and complementary decks of 40 cards each. The two closure computations test 69322456 and 194329181 combinations. Their residual nullities are zero and one respectively. To repeat the size-19 calculation at a second prime, run node examples.cjs --alternate. This additional evaluation discards no poles and gives the same rank conclusion.
