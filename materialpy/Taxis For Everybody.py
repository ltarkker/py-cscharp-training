from collections import Counter
import math

def taxis_for_everybody():
    groups = list(map(int, input().split()))
    count = Counter(groups)

    total = count[4] 
    total += count[3]  
    count[1] = max(0, count[1] - count[3])  
    total += count[2] // 2  
    if count[2] % 2:
        total += 1
        count[1] = max(0, count[1] - 2)

    total += math.ceil(count[1] / 4)

    print(total)
