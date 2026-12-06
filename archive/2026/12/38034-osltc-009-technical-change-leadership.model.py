def gate(observable, enough_samples, integrity_ok, regression, rollback_safe):
    # Known failure takes precedence over missing evidence.
    if not integrity_ok or regression:
        return 'rollback-review' if rollback_safe else 'forward-recovery-review'
    if not observable or not enough_samples:
        return 'pause'
    return 'advance-review'

from itertools import product
for a, b, c, d, e in product([False, True], repeat=5):
    result = gate(a, b, c, d, e)
    assert (result == 'advance-review') == (a and b and c and not d)
    assert (result == 'pause') == (c and not d and (not a or not b))
    assert (result == 'rollback-review') == ((not c or d) and e)
    assert (result == 'forward-recovery-review') == ((not c or d) and not e)
print('32/32 input combinations passed; 128 assertions')
