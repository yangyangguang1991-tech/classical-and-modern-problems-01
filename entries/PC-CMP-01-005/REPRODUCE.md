# Reproducing the result

Use Node.js 20 or later. No external packages are needed. From this directory run

~~~sh
node examples.cjs
~~~

The array of counts for gains zero, one and two is [544, 3110, 74842]. The sieve starts at five. It factors each prime minus one and reduces the order by modular power tests.
