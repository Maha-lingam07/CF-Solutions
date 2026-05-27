str = list(input().split("+"))
str.sort()
a = ""
for i in str:
    a = a + i + "+"

print(a[:-1:])