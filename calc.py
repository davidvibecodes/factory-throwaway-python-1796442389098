def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def negate(a):
    return subtract(0, a)


def keep(a):
    return negate(negate(a))


def multiply(a, b):
    return a * b


def identity(a):
    return a
