z = int(input())
a = input()
b = a.count("A")
c = z - b
if(b>c):
    print("Anton")
elif(b<c):
    print("Danik")
else:
    print("Friendship")