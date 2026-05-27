i,j,k = input().split()
a = int(i)
b = 0
for i in range(1,int(k)+1):
    b = b + (i*a)

if(b - int(j) <=0):
    print(0)
else:
    print(b - int(j))