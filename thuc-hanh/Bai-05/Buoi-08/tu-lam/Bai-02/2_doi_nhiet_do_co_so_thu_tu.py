n = int(input("Nhap n: "))

nhiet_do_c = list(range(0, n * 5, 5))

nhiet_do_f = map(lambda c: c * 9 / 5 + 32, nhiet_do_c)

for stt, f in enumerate(nhiet_do_f, start = 1):
    print (stt, f"{f:.1f}")