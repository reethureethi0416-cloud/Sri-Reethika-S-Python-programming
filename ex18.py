n = int(input("enter:"))
cars = {}
collected = 0
for i in range(n):
    data = input().split()
    action = data[0]
    number = data[1]
    time = data[2]
    h = int(time[0:2])
    m = int(time[3:5])
    minutes = h * 60 + m
    if action == "IN":
        if number in cars:
            print(number, "ALREADY INSIDE")
        else:
            cars[number] = minutes
    else:

        if number not in cars:
            print(number, "NOT FOUND")
        else:
            entry = cars[number]
            stay = minutes - entry
            if stay <= 60:
                fee = 20
            else:
                extra = stay - 60
                hours = (extra + 59) // 60
                fee = 20 + hours * 10
            print(number, "paid", fee, "for", stay, "min")
            collected = collected + fee
            del cars[number]
print("Still inside:", len(cars))
print("Collected:", collected)