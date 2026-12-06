class InvalidPort(ValueError):
    pass

def port(n):
    if n == 0 or n > 65535:
        raise InvalidPort()
    return n

def fallback(n):
    try:
        return port(n)
    except InvalidPort:
        return 443

def reserve(n, state):
    state['active'] = True
    try:
        return port(n)
    except InvalidPort:
        state['active'] = False
        raise

assert port(8080) == 8080
for invalid in (0, 65536):
    try:
        port(invalid)
    except InvalidPort:
        pass
    else:
        raise AssertionError('invalid input accepted')
assert fallback(0) == 443
state = {'active': False}
try:
    reserve(0, state)
except InvalidPort:
    pass
else:
    raise AssertionError('invalid reservation accepted')
assert not state['active']
assert reserve(8080, state) == 8080 and state['active']
print('6 reference-model checks passed; Zig compiler not tested')
