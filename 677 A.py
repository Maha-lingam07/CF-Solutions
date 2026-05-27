a,b = input().split(" ")
c = input().split(" ")

sum = 0
for i in range(int(a)):
    if(int(c[i]) > int(b)):
        sum += 2
    else:
        sum += 1
print(sum)