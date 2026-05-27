a,b = input().split()

a = int(a)

for i in range(int(b)):
    if(a % 10 == 0):
        a = a//10
    else:
        a -= 1
        
print(a)