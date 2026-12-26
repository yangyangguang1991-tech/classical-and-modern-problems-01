# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

Both examples solve for roots of equal-arm half-lines with a finite prefix and an exactly free tail. The code prints six numerical residuals, with a tolerance of 2 times 10 to the power minus 10, and the corresponding limiting targets.
