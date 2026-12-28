# How a processor works

The code from the Code with Nasir video "How a processor works". Built by Claude.

## sort.c: the same numbers, mixed and sorted

Adds up only the big numbers of a list, first mixed, then sorted.

```
gcc -O1 -fno-if-conversion -fno-if-conversion2 -fno-tree-vectorize sort.c -o sort
./sort
```

The three `-fno-...` options switch off compiler steps that avoid the problem. Our run:

```
mixed list:  2.09 seconds
sorted list: 0.19 seconds
same sum: yes
```

With `gcc -O2 sort.c -o sort`, both lists took 0.34 seconds.

## chase.c: cache and memory

Measures how long it takes to get one number from a small list that fits in the cache, and from a very big one that doesn't.

```
gcc -O2 chase.c -o chase
./chase
```

Your numbers will differ: they depend on the processor and on what else is running.
