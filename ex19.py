balance = int(input("enter:"))
n = int(input())
done = 0
blocked = 0
spent = 0
for i in range(1, n + 1):
    data = input().split()
    start = int(data[0])
    end = int(data[1])
    hour = int(data[2])
    stations = abs(start - end)
    fare = 10 + (stations * 2)
    if (hour >= 8 and hour <= 10) or (hour >= 17 and hour <= 19):
        fare = fare + 5
    if balance >= fare:
        balance = balance - fare
        spent = spent + fare
        done = done + 1
        print("Trip", i, ":", fare, "| Balance", balance)
    else:
        blocked = blocked + 1
        print("Trip", i, ": BLOCKED (need", fare, ", have", balance, ")")
print("Done", done, ", Blocked", blocked, ", Spent", spent)
