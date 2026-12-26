# Reproducing the result

Use Python 3.11 or later with the standard library. Run the commands from this folder with assertions enabled.

~~~sh
python verify.py
~~~

The partition check covers 5759 partitions with minimum ratio 346/23 and least integer margin one. Finite examples include 50784 ordered pairs of labels and 4048 missing pairs. The local examples illustrate the identities. The uniform argument uses the elimination lemma in the article.

Also run python groups.py for the preliminary bounds. At eight labels the local examples give 168 labelled arrows and 5418 compatible pairs. For k from 17 through 27 the dynamic recursion and the enumeration of partitions must agree at every size. The first and last ratios are 47/8 and 332/13.
