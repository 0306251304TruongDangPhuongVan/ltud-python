def thong_ke_chu_so(n):
    count = 0
    total = 0

    if n == 0:
        return 1, 0

    while n > 0:
        chu_so = n % 10

        if chu_so % 2 == 0:
            count += 1

        total += chu_so
        n = n // 10

    return count, total


n = int(input("Nhap n: "))

so_chu_so_chan, tong_chu_so = thong_ke_chu_so(n)

print(so_chu_so_chan)
print(tong_chu_so)