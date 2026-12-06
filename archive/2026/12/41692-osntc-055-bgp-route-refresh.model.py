def refresh_allowed(capability, requested_family, peer_families):
    return capability and requested_family in peer_families

def reconcile(previous, replayed, end_seen):
    # Single peer and family; all replayed routes accepted by policy.
    return set(replayed) if end_seen else set(previous) | set(replayed)

family = (1, 1)
assert refresh_allowed(True, family, {family})
assert not refresh_allowed(False, family, {family})
assert not refresh_allowed(True, (2, 1), {family})
old = {'192.0.2.0/24', '198.51.100.0/24'}
new = {'192.0.2.0/24', '203.0.113.0/24'}
assert reconcile(old, new, False) == old | new
assert reconcile(old, new, True) == new
assert reconcile(old, set(), True) == set()
print('6/6 model checks passed')
