idx = 1

for i in range(5):
    a = input()
    if("1" in a):
        row = idx
        j = a.index("1")
        col = j//2 + 1
    else:
        idx +=1
        
print(abs(row - 3) + abs(col - 3))
        

        
        