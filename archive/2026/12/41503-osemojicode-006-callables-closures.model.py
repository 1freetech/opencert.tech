def make_label(prefix):
    return lambda name: f'{prefix} {name}'

greet = make_label('Port')
assert greet('eth0') == 'Port eth0'
assert greet('eth1') == 'Port eth1'
assert make_label('Rack')('A') == 'Rack A'
assert greet('eth0') == 'Port eth0'
print('4/4 reference model assertions passed')
