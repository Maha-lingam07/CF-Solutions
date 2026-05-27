n = int(input())
for i in range(n):
    k = int(input())
    j = input().split()
    l = [int(i) for i in j]
    l.sort()
    while(len(l)>2):
        avg = (l[0] + l[1])//2
        l.pop(0)
        l.pop(0)
        l = [avg]+l
    print((l[0] + l[1])//2)