#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int less(const void *a, const void *b) { return *(int *)a - *(int *)b; }
double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec / 1e9; }

long count(int *list, int n) {
    long sum = 0;
    for (int round = 0; round < 20000; round++)
        for (int i = 0; i < n; i++)
            if (list[i] >= 128) sum += list[i];
    return sum;
}

int main(void) {
    enum { N = 32768 };
    static int list[N];
    srand(1);
    for (int i = 0; i < N; i++) list[i] = rand() % 256;
    double a = now(); long s = count(list, N);
    double b = now();
    qsort(list, N, sizeof(int), less);
    double c = now(); long t = count(list, N);
    double d = now();
    printf("mixed list:  %.2f seconds\nsorted list: %.2f seconds\nsame sum: %s\n", b - a, d - c, s == t ? "yes" : "no");
}
