from collections import Counter

def solve():
    l = []
    with open('input.txt', 'r') as f:
        for num in f:
            l.append(int(num))
    m = Counter(l).most_common(3)
    t = 1
    for i in m:
        t = t * i[0]
    print(t)
    
def solve2():
    l = []
    with open('input.txt', 'r') as f:
        for num in f:
            l.append(int(num))
    m = Counter(l).most_common()[-3:]
    t = 1
    for i in m:
        t = t * i[0]
    print(t)
    
solve()
solve2()