# Round 1, program 2: which name does a function see?
limit = 25.0


def is_dry(moisture):
    return moisture < limit


def set_limit(value):
    limit = value
    return limit


print(is_dry(24.0))
print(set_limit(30.0))
print(is_dry(28.0))

count = 0


def count_dry(values):
    global count
    for v in values:
        if is_dry(v):
            count += 1
    return count


print(count_dry([20.0, 30.0, 24.9]))
print(count_dry([10.0]))


def make_counter():
    seen = 0

    def bump():
        nonlocal seen
        seen += 1
        return seen
    return bump


a = make_counter()
b = make_counter()
a()
a()
print(a(), b())
