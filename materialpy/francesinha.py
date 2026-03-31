def ultimate_francesinha():
    t = int(input())
    for _ in range(t):
        b, c, l, s = map(int, input().split())
        print(min(b, c, l, s))
