# Round 3, program 8: halving a list to find the first reading below a threshold
moisture = [41.0, 38.5, 35.0, 31.0, 28.5, 24.0, 22.5, 21.0, 19.5]
steps = []


def first_below(values, threshold, low=0, high=None):
    if high is None:
        high = len(values)
    steps.append((low, high))
    if low >= high:
        return low
    mid = (low + high) // 2
    if values[mid] < threshold:
        return first_below(values, threshold, low, mid)
    return first_below(values, threshold, mid + 1, high)


i = first_below(moisture, 25.0)
print(i, moisture[i])
print(len(steps), steps[:3])

steps.clear()
print(first_below(moisture, 50.0), len(steps))

steps.clear()
j = first_below(moisture, 10.0)
print(j, j == len(moisture), steps[-1])


def first_below_loop(values, threshold):
    low, high = 0, len(values)
    rounds = 0
    while low < high:
        rounds += 1
        mid = (low + high) // 2
        if values[mid] < threshold:
            high = mid
        else:
            low = mid + 1
    return low, rounds


print(first_below_loop(moisture, 25.0))
print(first_below_loop(moisture[::-1], 25.0))

halves = 0
n = 1000
while n > 1:
    n //= 2
    halves += 1
print(halves)
