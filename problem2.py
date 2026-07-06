from math import ceil, floor


def expandNormal(nights):
    return 2*nights+1

def rewindNormal(num, nights):
    afterNights1 = expandNormal(nights)
    return ceil(num / afterNights1)

def rewindSides(num, nights):
    return max(min(floor(num/2) - nights + 1, rewindNormal(num, nights)), 1)

cowNum = int(input())
cowLine = input().strip()

ranges = cowLine.split("0")
if cowLine == "":
    print(0)
if "1" in ranges:
    print(cowLine.count("1"))
    exit()
elif len(ranges) == 1:
    print(1)
    exit()
first = ranges.pop(0)
last = ranges.pop()

x = 0
while x < len(ranges):
    if ranges[x] == "11":
        print(cowLine.count("1"))
        exit()
    elif ranges[x] == "":
        ranges.pop(x)
        x -= 1
    x += 1

if len(ranges) != 0:
    minNights = min(len(x) for x in ranges)
    minNights = (minNights - 2)/2 if minNights % 2 == 0 else (minNights - 1)/2
    if first != "":
        minNights = min(minNights, len(first) - 1)
    if last != "":
        minNights = min(minNights, len(last) - 1)
else:
    if first == "":
        minNights = len(last) - 1
    elif last == "":
        minNights = len(first) - 1
    else:
        minNights = min(len(first), len(last)) - 1

startingCows = sum(rewindNormal(len(x), minNights) for x in ranges)
if first != "":
    startingCows += rewindSides(len(first), minNights)
if last != "":
    startingCows += rewindSides(len(last), minNights)

print(int(startingCows))
