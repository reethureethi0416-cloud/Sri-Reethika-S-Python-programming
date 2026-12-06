capacity = int(input("Enter capacity: "))
n = int(input("Enter number of people: "))
weights = []
print("Enter weights:")
for i in range(n):
    w = int(input())
    weights.append(w)
total = 0
inside = 0
for i in range(n):
    if total + weights[i] <= capacity:
        total = total + weights[i]
        inside = inside + 1
    else:
        break
waiting = n - inside
if waiting == 0:
    print("ALL IN", total)
else:
    print(inside, total, "WAITING", waiting)