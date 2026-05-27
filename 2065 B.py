def checker(a):
    for i in range(len(a)-1):
        if(a[i] == a[i+1]):
            return 1
    return len(a)

n = int(input())
for i in range(n):
    print(checker(input()))