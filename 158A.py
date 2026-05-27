n,k = input().split()

s = input().split()

count = 0

for i in s:
    if(int(i) >= int(s[int(k)-1]) and int(i)>0):
        count = count + 1        

print(count)