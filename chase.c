#include <stdio.h>
#include <stdlib.h>
#include <time.h>

double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

/* follow a random chain, so the processor can't prepare the next number */
double test(size_t bytes) {
    size_t n = bytes / 64, steps = 20000000;
    size_t (*a)[8] = aligned_alloc(64, n * 64), *order = malloc(n * sizeof *order);
    for (size_t i = 0; i < n; i++) order[i] = i;
    for (size_t i = n - 1; i > 0; i--) { size_t j = (((size_t)rand() << 20) ^ rand()) % (i + 1), t = order[i]; order[i] = order[j]; order[j] = t; }
    for (size_t i = 0; i < n; i++) a[order[i]][0] = order[(i + 1) % n];
    size_t p = 0;
    for (size_t i = 0; i < n; i++) p = a[p][0];
    double s = now();
    for (size_t i = 0; i < steps; i++) p = a[p][0];
    double e = now();
    volatile size_t keep = p; (void)keep; free(a); free(order);
    return (e - s) / steps;
}
int main(void) {
    printf("small list, in the cache: %.1f nanoseconds\n", test(16 << 10));
    printf("huge list, in the RAM:    %.1f nanoseconds\n", test((size_t)2 << 30));
}
