n = int(input("enter:"))
total = 0
for i in range(n):
    data = input().split()
    name = data[0]
    taken = int(data[1])
    returned = int(data[2])
    if returned < taken:
        print(name + ": INVALID")
    else:
        days = returned - taken
    if days <= 14:
            fine = 0
    elif days <= 21:
            fine = (days - 14) * 2
    else:
            fine = 14 + (days - 21) * 5
    if fine > 100:
            fine = 100
    print(name + ":", days, "days, fine", fine)
    total = total + fine

print("Collected:", total)