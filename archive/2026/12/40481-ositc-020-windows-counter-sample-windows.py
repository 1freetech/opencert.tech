def events_per_second(a, b):
    ta, ca = a
    tb, cb = b
    if tb <= ta or cb < ca:
        return None
    return (cb - ca) / (tb - ta)

samples = [(0, 1000), (2, 1600), (20, 2500)]
for i, j in [(0, 1), (1, 2), (0, 2)]:
    a, b = samples[i], samples[j]
    print(f"{a[0]}-{b[0]} s: {events_per_second(a, b):.1f} events/s")
assert events_per_second((20, 2500), (21, 12)) is None
assert events_per_second((20, 2500), (20, 2600)) is None
assert events_per_second((20, 2500), (30, 2500)) == 0
