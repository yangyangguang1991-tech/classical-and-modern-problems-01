# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The nested numerical search gives a critical constant near 1.045165. The second calculation uses a grid of directions with analytic Lipschitz corrections and numerical margins. These floating-point estimates are not certified intervals. The final examples test periodic eigenlines and report multiplier moduli and residuals.
