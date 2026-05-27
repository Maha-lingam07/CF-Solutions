def eleph(n):
    if(n<=5):
        return 1
    c = 0
    while(n>5):
        n = n - 5
        c+=1
    return c+1

print(eleph(n = int(input())))