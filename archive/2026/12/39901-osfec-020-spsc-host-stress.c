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
#include <pthread.h>
#include <sched.h>
enum { ITEMS = 2000000 };
static struct ring r;
static void *producer(void *ignored) {
    (void)ignored;
    for (unsigned i = 0; i < ITEMS; ++i) while (!push(&r, i)) sched_yield();
    return NULL;
}
static void *consumer(void *ignored) {
    (void)ignored;
    for (unsigned i = 0; i < ITEMS; ++i) {
        unsigned got;
        while (!pop(&r, &got)) sched_yield();
        assert(got == i);
    }
    return NULL;
}
int main(void) {
    pthread_t p, c;
    assert(!pthread_create(&p,NULL,producer,NULL));
    assert(!pthread_create(&c,NULL,consumer,NULL));
    assert(!pthread_join(p,NULL));
    assert(!pthread_join(c,NULL));
    unsigned v;
    assert(!pop(&r,&v));
    printf("%d consecutive values received in exact order\n", ITEMS);
}
