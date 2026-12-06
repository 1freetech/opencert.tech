def status(n, cap=1000, threshold=80, warning_only=False):
    if n > cap:
        return 'warn' if warning_only else 'limit-exceeded'
    return 'warn' if n*100 >= cap*threshold else 'normal'

assert [status(n) for n in [799,800,1000,1001]] == [
    'normal','warn','warn','limit-exceeded']
assert status(1001,warning_only=True) == 'warn'
print('5 BGP model cases passed')
