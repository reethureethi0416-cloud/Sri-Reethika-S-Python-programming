n = int(input("enter:"))

a = []

for i in range(n):
    x = int(input())
    a.append(x)

count = 1
maximum = 1
start = 1
position = 1

for i in range(1, n):
    if a[i] > a[i-1]:
        count = count + 1
    else:
        count = 1
        position = i + 1

    if count > maximum:
        maximum = count
        start = position

print(maximum, start)
