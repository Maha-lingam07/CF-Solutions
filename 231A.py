n = int(input())
ans = 0
for i in range(n):
    a,b,c = input().split()
    sum = int(a)+int(b)+int(c)
    if(sum > 1):
        ans += 1
print(ans)