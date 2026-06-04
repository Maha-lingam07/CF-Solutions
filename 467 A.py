n = int(input())
ans = 0

for i in range(n):
    a,b = input().split()
    diff = int(b) - int(a)
    if(diff > 1):
        ans +=1
print(ans)