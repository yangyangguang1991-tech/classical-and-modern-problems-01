# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

Allow several minutes for integer interval arithmetic. The low-detuning calculation verifies 2390 cells and 1524992 segments. The two high-detuning computations give 232 and 158 cells, using different initial curves and meshes with the same arithmetic. A separate numerical comparison tests 20 returns. Any failed coverage or inequality check stops the program.
