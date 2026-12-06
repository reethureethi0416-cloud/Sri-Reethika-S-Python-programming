n = int(input("enter:"))
topper = "none"
highest = -1
for i in range(n):
    data = input().split()
    name = data[0]
    marks = []
    for j in range(1, 6):
        marks.append(int(data[j]))
    fail = 0
    pos = -1
    for j in range(5):
        if marks[j] < 35:
            fail = fail + 1
            pos = j
    grace = False
    if fail == 1 and marks[pos] >= 30:
        marks[pos] = 35
        grace = True

    total = 0
    for j in range(5):
        total = total + marks[j]
    if fail == 0 or grace == True:
        if grace == True:
            print(name + ": Total", total, "PASS (Grace)")
        else:
            print(name + ": Total", total, "PASS")
        if total > highest:
            highest = total
            topper = name
    else:
        print(name + ": Total", total, "FAIL")
print("Topper:", topper)
