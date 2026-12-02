#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#define TASKS 3u
#define ALL ((1u << TASKS) - 1u)

typedef struct {
    uint32_t last[TASKS];
    unsigned seen;
    bool fault;
} Supervisor;

static const uint32_t deadline[TASKS] = {100u, 200u, 300u};

static bool healthy(Supervisor *s, uint32_t now) {
    if (s->fault) return false;
    for (unsigned i = 0; i < TASKS; ++i) {
        if ((uint32_t)(now - s->last[i]) >= deadline[i]) {
            s->fault = true;
            return false;
        }
    }
    return s->seen == ALL;
}

static bool progress(Supervisor *s, unsigned id, uint32_t now) {
    if (id >= TASKS || s->fault) return false;
    (void)healthy(s, now); /* Check expiry before accepting progress. */
    if (s->fault) return false;
    s->last[id] = now;
    s->seen |= 1u << id;
    return true;
}

static Supervisor start(uint32_t now) {
    return (Supervisor){{now, now, now}, 0u, false};
}

#define CHECK(x) do { if (!(x)) { puts("FAIL: " #x); return 1; } } while (0)
int main(void) {
    Supervisor s = start(0u);
    CHECK(!healthy(&s, 0u));
    CHECK(progress(&s, 0u, 10u));
    CHECK(progress(&s, 1u, 20u));
    CHECK(progress(&s, 2u, 30u));
    CHECK(healthy(&s, 109u));
    puts("PASS: startup and healthy tasks");
    CHECK(!healthy(&s, 110u));
    CHECK(!progress(&s, 0u, 111u));
    CHECK(!healthy(&s, 112u));
    puts("PASS: exact deadline and latched fault");
    s = start(0u);
    CHECK(!progress(&s, TASKS, 1u));
    CHECK(!progress(&s, 0u, 100u));
    puts("PASS: invalid ID and late progress");
    s = start(UINT32_MAX - 20u);
    CHECK(progress(&s, 0u, UINT32_MAX - 10u));
    CHECK(progress(&s, 1u, UINT32_MAX - 9u));
    CHECK(progress(&s, 2u, UINT32_MAX - 8u));
    CHECK(healthy(&s, 88u));
    CHECK(!healthy(&s, 89u));
    puts("PASS: timestamp wraparound");
    return 0;
}
