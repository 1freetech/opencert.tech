#include <stdint.h>
#include <assert.h>
#include <stdio.h>

/* Full-range 16-bit up-counter; interval must be 1..65535 ticks. */
static uint16_t elapsed(uint16_t first, uint16_t second) {
    return (uint16_t)((uint32_t)second - (uint32_t)first);
}

int main(void) {
    assert(elapsed(1000, 2000) == 1000);
    assert(elapsed(65000, 464) == 1000);
    assert(elapsed(65535, 0) == 1);
    assert(elapsed(42, 42) == 0); /* ambiguous/invalid measurement */
    printf("4/4 capture arithmetic checks passed\n");
    return 0;
}
