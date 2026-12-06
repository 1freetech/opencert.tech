def may_leave_init(local_strict, peer_b_bit, bfd_up, two_way_hello):
    return two_way_hello and (not (local_strict and peer_b_bit) or bfd_up)

assert not may_leave_init(True, True, False, True)
assert may_leave_init(True, True, True, True)
assert may_leave_init(True, False, False, True)
assert may_leave_init(False, True, False, True)
assert not may_leave_init(True, True, True, False)
print('5/5 simplified admission checks passed')
