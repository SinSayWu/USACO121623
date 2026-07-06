cowNum, caneNum = [int(x) for x in input().strip().split()]
cows = [int(x) for x in input().strip().split()]
canes = [int(x) for x in input().strip().split()]

for cane in canes:
    bottom = 0
    top = cane
    for i, cow in enumerate(cows):
        if cow >= top:
            cows[i] += cane
            break
        elif cow <= bottom:
            continue
        reachable = cow - bottom
        cows[i] += reachable
        cane -= reachable
        bottom = cow

for cow in cows:
    print(cow)
