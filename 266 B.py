def change(q):
    i,j = 0,1
    while(j<len(q)):
        if(q[i]=='B' and q[j]=='G'):
            q[i],q[j] = 'G','B'
            i +=2
            j+=2
        else:
            i += 1
            j += 1
    return q

n,s = input().split()
q = list(input())

for i in range(int(s)):
    q = change(q)
result = "".join(q)
print(result)

