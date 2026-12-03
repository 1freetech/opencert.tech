#include <stdbool.h>
#include <stdio.h>

typedef enum { LOW, HIGH, UNDEFINED, INVALID } Level;

static Level classify(int mv) {
    if (mv < 0 || mv > 3300) return INVALID;
    if (mv <= 990) return LOW;
    if (mv >= 2310) return HIGH;
    return UNDEFINED;
}

static bool active(Level level, bool active_low, bool *out) {
    if (level != LOW && level != HIGH) return false;
    *out = (level == HIGH) != active_low;
    return true;
}

#define CHECK(x) do { if (!(x)) { puts("FAIL: " #x); return 1; } } while (0)
int main(void) {
    bool state = false;
    CHECK(classify(0) == LOW && classify(990) == LOW);
    CHECK(classify(991) == UNDEFINED && classify(2309) == UNDEFINED);
    CHECK(classify(2310) == HIGH && classify(3300) == HIGH);
    puts("PASS: threshold boundaries");
    CHECK(active(LOW, true, &state) && state);
    CHECK(active(HIGH, true, &state) && !state);
    CHECK(active(HIGH, false, &state) && state);
    CHECK(active(LOW, false, &state) && !state);
    puts("PASS: active-low and active-high");
    CHECK(!active(UNDEFINED, true, &state));
    CHECK(classify(-1) == INVALID && classify(3301) == INVALID);
    CHECK(!active(INVALID, false, &state));
    puts("PASS: reject indeterminate readings");
    return 0;
}
