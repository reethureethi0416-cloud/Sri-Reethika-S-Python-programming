s = input()

count = 0
maximum = 0
start = 0
position = 0

for i in range(len(s)):
    if s[i] == '0':
        if count == 0:
            position = i

        count = count + 1

        if count > maximum:
            maximum = count
            start = position

    else:
        count = 0

if maximum == 0:
    print("ALL LIT")
else:
    print(maximum, start + 1)