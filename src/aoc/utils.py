def tee(a):
    print(a)
    return a


def expect(a, b):
    if a != b:
        raise ValueError(f"{a} != {b}")
