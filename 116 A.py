n = int(input())

p = 0
ans = -1

for i in range(n):
    a,b = input().split()
    p -= int(a)
    p += int(b)
    if(p > ans):
        ans = p

print(ans)