# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The two exhaustive ruler catalogues can take tens of minutes on a single core. The output contains six cases and 39 interval sizes. The final maximizer counts in order are 12, 5, 30, 5, 30 and 2. The program checks each listed deletion set directly against every family. It never uses the table of span bounds in the direct catalogue.

Run node occupancy.cjs for the finite-field example. It checks all 237169 affine pairs and the occupancy total 1019981.
