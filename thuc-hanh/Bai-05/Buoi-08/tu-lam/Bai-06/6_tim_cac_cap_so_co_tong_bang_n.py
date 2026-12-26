n = int(input("Nhap n: "))

found = False

for a in range(1, n):
    for b in range(a + 1, n + 1):
        if a + b == n:
            print(a, b)
            found = True

if found == False:
    print("Khong co")