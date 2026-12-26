def la_so_nguyen_to(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

n = int(input("Nhap n: "))

count = 0
total = 0

for i in range(2, n + 1):
    if la_so_nguyen_to(i):
        count += 1
        total += i

print(count)
print(total)