a,b = input().split()
a,b = int(a),int(b)

c = 0
while(a<=b):
    c+=1
    a = 3*a
    b = 2*b

print(c)