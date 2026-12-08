# Round 1, program 1: names and the lists they point at
readings = [21.5, 22.0, 23.5]
backup = readings
readings.append(24.0)
print(len(backup))

copy = readings[:]
copy[0] = 0.0
print(readings[0], copy[0])

houses = {"GH-A": readings}
houses["GH-A"].pop()
print(readings)

grid = [[0] * 2] * 3
grid[0][1] = 5
print(grid)

pair = (readings, copy)
pair[0].clear()
print(len(readings), len(copy), len(pair[0]))
