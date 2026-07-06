from math import ceil, floor


numCases = int(input())
for _ in range(numCases):
    aspN = int(input())
    height = [int(x) for x in input().strip().split()]
    velocity = [int(x) for x in input().strip().split()]
    wish = [int(x) for x in input().strip().split()]
    success = [False]*aspN
    asps = [None]*aspN
    for i in range(aspN):
        asps[wish[i]] = [velocity[i], height[i]]

    intervals = []
    x = 0
    while x < aspN - 1:
        interval = [float("-inf"), float("inf")]
        mainPlant = asps[x]
        y = x + 1
        while y < aspN:
            subPlant = asps[y]
            if mainPlant[0] == subPlant[0]:
                if mainPlant[1] >= subPlant[1]:
                    subInterval = [float("-inf"), float("inf")]
                    y += 1
                    continue
                else:
                    subInterval = [0, 0]
                    y += 1
                    continue

            intersection = (subPlant[1] - mainPlant[1])/(mainPlant[0] - subPlant[0])
            if mainPlant[0] > subPlant[0]:
                subInterval = [(intersection + 1) if intersection % 1 == 0 else ceil(intersection), float("inf")]
            elif mainPlant[0] < subPlant[0]:
                subInterval = [float("-inf"), (intersection - 1) if intersection % 1 == 0 else floor(intersection)]

            interval = [max(interval[0], subInterval[0]), min(interval[1], subInterval[1])]
            y += 1
        intervals.append(interval)
        x += 1
    if len(intervals) == 0:
        print(0)
        continue
    mainInterval = [max(intervals[x][0] for x in range(len(intervals))), min(intervals[x][1] for x in range(len(intervals)))]
    if mainInterval[0] > mainInterval[1]:
        print(-1)
    else:
        print(int(max(mainInterval[0], -1)))
