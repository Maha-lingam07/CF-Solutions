n = int(input())
val = 0
for i in range(n):
    k = input()
    if("+" in k):
        val = val + 1
    else:
        val = val - 1
        
print(val)