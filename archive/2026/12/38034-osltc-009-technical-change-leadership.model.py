def gate(observable, enough_samples, integrity_ok, regression, rollback_safe):
    if not observable or not enough_samples:
        return 'pause'
    if not integrity_ok or regression:
        return 'rollback-review' if rollback_safe else 'forward-recovery-review'
    return 'advance-review'

assert gate(True, True, True, False, True) == 'advance-review'
assert gate(False, True, True, False, True) == 'pause'
assert gate(True, False, True, False, True) == 'pause'
assert gate(True, True, True, True, True) == 'rollback-review'
assert gate(True, True, False, True, False) == 'forward-recovery-review'
print('5/5 illustrative decision cases passed')
