#include <atomic>
#include <barrier>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <thread>

using Raw = std::uint64_t;
using Counter = std::atomic<Raw>;
constexpr auto relaxed
    = std::memory_order_relaxed;
constexpr auto assumed_line = 64;
constexpr std::uint64_t increments
    = 100000;

struct alignas(assumed_line) Adjacent {
    Counter a{0};
    Counter b{0};
};
struct alignas(assumed_line) Slot {
    Counter value{0};
};
struct Separated {
    Slot a;
    Slot b;
};

static_assert(
    offsetof(Adjacent, b)
    + sizeof(Counter) <= assumed_line
);
static_assert(
    offsetof(Separated, b)
    >= assumed_line
);

void run(
    const char* name,
    Counter& a, Counter& b
) {
    std::barrier gate(3);
    auto increment =
        [&](Counter& target) {
            gate.arrive_and_wait();
            for (Raw i = 0;
                 i < increments; ++i) {
                target.fetch_add(
                    1, relaxed);
            }
        };
    std::jthread first([&] {
        increment(a);
    });
    std::jthread second([&] {
        increment(b);
    });
    gate.arrive_and_wait();
    first.join();
    second.join();
    std::cout << name << ": "
        << a.load(relaxed)
        << ' '
        << b.load(relaxed)
        << '\n';
}

int main() {
    Adjacent adjacent;
    Separated separated;
    run("adjacent", adjacent.a,
        adjacent.b);
    run("separated", separated.a.value,
        separated.b.value);
    std::cout
        << "second-counter offsets: "
        << offsetof(Adjacent, b)
        << ' '
        << offsetof(Separated, b)
        << " bytes\n";
}
