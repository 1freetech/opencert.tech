def countdown(n):
    out = []
    while n > 0:
        out.append(n)
        n -= 1
    return out

assert countdown(4) == [4,3,2,1]
assert countdown(0) == []
assert countdown(1) == [1]
print('3 countdown model cases passed')
