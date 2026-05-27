n = int(input())
for i in range(n):
    a,b = input().split()
    c = int(a)-int(b)+1
    if(c>=0 and c%9 == 0):
            print("YES")
    else:
        print("NO")