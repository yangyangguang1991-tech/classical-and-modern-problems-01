# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The rows report order, number tested, maximal rank count and single-candidate count. All eight labelled graphs of order three and all 1024 of order five are tested. The latter have 720 maximal-rank cases and 840 single-candidate outcomes. The remaining samples use a specified deterministic integer generator.
