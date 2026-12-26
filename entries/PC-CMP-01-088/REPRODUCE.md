# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The four rescaled upper estimates for width two decrease from about 5.4202 to 5.1860. The program checks that the signed polynomial is negative at the two endpoints of the trial interval. The evaluations use floating-point arithmetic.
