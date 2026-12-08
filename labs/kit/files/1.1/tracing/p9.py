# Round 3, program 9: iterators that run out, and methods that return None
temps = [21.0, 27.5, 19.0, 30.5]

hot = filter(lambda t: t > 25, temps)
print(list(hot))
print(list(hot))

pairs = zip(["GH-A", "GH-B", "GH-C"], temps)
first = next(pairs)
print(first, len(list(pairs)))

doubled = (t * 2 for t in temps)
print(sum(doubled), sum(doubled))

ordered = temps.sort()
print(ordered, temps[0])

ranked = sorted(temps, reverse=True)
ranked.append(0.0)
print(len(temps), len(ranked))

names = ["GH-B", "GH-A"]
names = names.reverse() or names
print(names)

totals = dict.fromkeys(["GH-A", "GH-B"], [])
totals["GH-A"].append(5)
print(totals)

totals = {house: [] for house in ["GH-A", "GH-B"]}
totals["GH-A"].append(5)
print(totals)


def running(values):
    total = 0
    for v in values:
        total += v
        yield total


r = running([10, 20, 30])
print(next(r), next(r))
print(list(r), list(r))

words = "dry,ok,,dry".split(",")
print(len(words), words.count("dry"), words.index(""))
text = " ".join(w.upper() for w in words if w)
print(text)
