# Round 1, program 3: functions that change what they are given
def add_note(note, notes=[]):
    notes.append(note)
    return notes


first = add_note("door open")
second = add_note("fan stopped")
print(first)
print(first is second)


def rescale(values):
    for i in range(len(values)):
        values[i] = values[i] * 2


temps = [1, 2, 3]
result = rescale(temps)
print(temps, result)


def rescale_copy(values):
    values = [v * 2 for v in values]
    return values


out = rescale_copy(temps)
print(temps, out)

row = {"house": "GH-A", "temp": 21.0}
rows = [row, row]
rows[1]["temp"] = 30.0
print(rows[0]["temp"])
rows = [dict(row) for _ in range(2)]
rows[1]["temp"] = 15.0
print(row["temp"], rows[0]["temp"])
