#include <assert.h>
#include <stdbool.h>
#include <stdatomic.h>
#include <stdio.h>
#define N 8u
struct ring { unsigned data[N]; atomic_uint head, tail; };
static bool push(struct ring *q, unsigned v) {
    unsigned h = atomic_load_explicit(&q->head, memory_order_relaxed);
    unsigned n = (h + 1u) % N;
    if (n == atomic_load_explicit(&q->tail, memory_order_acquire)) return false;
    q->data[h] = v;
    atomic_store_explicit(&q->head, n, memory_order_release);
    return true;
}
static bool pop(struct ring *q, unsigned *v) {
    unsigned t = atomic_load_explicit(&q->tail, memory_order_relaxed);
    if (t == atomic_load_explicit(&q->head, memory_order_acquire)) return false;
    *v = q->data[t];
    atomic_store_explicit(&q->tail, (t + 1u) % N, memory_order_release);
    return true;
}
int main(void) {
    struct ring q = {0};
    unsigned v;
    assert(!pop(&q, &v));
    for (unsigned i = 0; i < N - 1u; ++i) assert(push(&q, i));
    assert(!push(&q, 99));
    for (unsigned i = 0; i < 4u; ++i) { assert(pop(&q, &v)); assert(v == i); }
    for (unsigned i = 7u; i < 11u; ++i) assert(push(&q, i));
    for (unsigned i = 4u; i < 11u; ++i) { assert(pop(&q, &v)); assert(v == i); }
    assert(!pop(&q, &v));
    puts("Empty, full, FIFO and wrap checks passed");
}
