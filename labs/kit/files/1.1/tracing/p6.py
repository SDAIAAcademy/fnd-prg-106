# Round 2, program 6: the order in which try, except, else and finally run
def parse(text):
    try:
        value = float(text)
    except ValueError:
        print("bad:", text)
        return None
    else:
        print("ok:", value)
        return value
    finally:
        print("done:", text)


def total(cells):
    result = 0.0
    for cell in cells:
        value = parse(cell)
        if value is None:
            continue
        result += value
    return result


print(total(["1.5", "x", "2"]))


def safe_ratio(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "no data"
    finally:
        print("ratio", a, b)


print(safe_ratio(3, 0))
print(safe_ratio(3, 2))


def first_number(cells):
    for i, cell in enumerate(cells):
        try:
            return i, float(cell)
        except ValueError:
            pass
    raise LookupError("no number")


print(first_number(["", "n/a", "7", "8"]))
try:
    first_number(["-"])
except LookupError as err:
    print("caught", err)
