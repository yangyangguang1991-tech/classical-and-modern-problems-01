# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The program checks the barrier identity at 480 integer inputs. Its other outputs are numerical. It evaluates the reflected path by matrix powers, uses direct recurrence for all four length residues, counts the exactly soluble phase grid and solves the normalized opposite-sign equation near angular ratio 0.82. The three scaled heights are about 0.2252, 0.2351 and 0.2402.
