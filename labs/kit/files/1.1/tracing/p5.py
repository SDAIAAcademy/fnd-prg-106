# Round 2, program 5: what belongs to the class and what to each object
class Logger:
    alarms = []
    made = 0

    def __init__(self, code):
        self.code = code
        self.readings = []
        Logger.made += 1

    def add(self, value):
        self.readings.append(value)
        if value > 30:
            self.alarms.append((self.code, value))
        return self

    def last(self):
        return self.readings[-1] if self.readings else None


a = Logger("LG-A")
b = Logger("LG-B")
a.add(28.0).add(31.5)
b.add(33.0)
print(len(a.readings), len(b.readings))
print(len(a.alarms), a.alarms is b.alarms)
print(Logger.made, a.made)

a.made = 10
print(Logger.made, a.made, b.made)

c = a
c.add(29.0)
print(a.last(), len(a.readings))

b.alarms = []
b.add(35.0)
print(len(Logger.alarms), len(b.alarms))

loggers = {"A": a, "B": b}
for key in loggers:
    loggers[key] = Logger("LG-" + key + "2")
print(a.code, loggers["A"].code, Logger.made)
