def test(a):
    b = str(a)
    for i in b:
        if (b.count(i) > 1):
            return True
    return False

year = int(input()) + 1
z = year

while(test(year)):
    year += 1
print(year)