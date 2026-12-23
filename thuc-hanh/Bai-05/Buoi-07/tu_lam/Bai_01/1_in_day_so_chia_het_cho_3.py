n = int(input())

co = False

for i in range(1, n + 1):
    if i % 3 == 0:
        print(i, end=" ")
        co = True

if co == False:
    print("Khong co")