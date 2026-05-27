str = input()
c = 0

for i in str:
    if(i.isupper()):
        c += 1
        
if(c > len(str)-c ):
    print(str.upper())
else:
    print(str.lower())