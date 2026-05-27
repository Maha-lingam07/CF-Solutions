n=int(input())
s = input()
i,j,c = 0,1,0
while(j<n):
    if(s[i]==s[j]):
        c+=1
    i+=1
    j+=1
print(c)